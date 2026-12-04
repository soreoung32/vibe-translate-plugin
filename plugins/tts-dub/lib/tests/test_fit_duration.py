"""tts-dub 단위 테스트 (기획서 12장 T1·T2·T4·T5·T7·T17·T18·T19 + 매칭·길이 파싱).
실행: python -X utf8 -m unittest discover -s lib/tests -v
실제 음성·과금과 무관하게 합성 신호로 돈다."""
import hashlib
import json
import os
import shutil
import sys
import tempfile
import unittest
import wave

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import naming as nm  # noqa: E402
import fit_duration as fd  # noqa: E402
import verify_audio as va  # noqa: E402

SR = fd.SR


def write_mono(path, x, sr=SR):
    s = np.round(np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(s.tobytes())


def write_stereo(path, x):
    s = np.round(np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())


def speechlike(sec, burst=0.8, pause=0.3, amp=0.5, seed=0):
    """말소리 흉내: burst초 소리 + pause초 무음 반복."""
    rng = np.random.default_rng(seed)
    out, t = [], 0.0
    while t < sec:
        n = int(min(burst, sec - t) * SR)
        tt = np.arange(n) / SR
        out.append((amp * np.sin(2 * np.pi * 220 * tt) * (0.6 + 0.4 * rng.random(n))).astype(np.float32))
        t += burst
        if t < sec:
            m = int(min(pause, sec - t) * SR)
            out.append(np.zeros(m, np.float32))
            t += pause
    x = np.concatenate(out)[:int(sec * SR)]
    x[:int(0.25 * SR)] = 0  # 앞 쉼
    return x


def regions_file(d, total_sec, intro=0.0, outro=0.0, original=None):
    total = int(round(total_sec * SR))
    b1 = int(round(intro * SR))
    b2 = total - int(round(outro * SR))
    R = {"status": "ok", "title": "test", "total_sec": total / SR, "source": "user", "total_samples": total,
         "regions": {"intro": {"sec": b1 / SR, "samples": b1, "start_sample": 0},
                     "dub": {"sec": (b2 - b1) / SR, "samples": b2 - b1, "start_sample": b1},
                     "outro": {"sec": (total - b2) / SR, "samples": total - b2, "start_sample": b2}},
         "original": {"needed": bool(b1 or total - b2), "path": original}}
    p = os.path.join(d, "regions.json")
    nm.save_json(p, R)
    return p


class FitTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix="ttsdub_test_")

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def run_fit(self, x, target, name="a", **kw):
        src = os.path.join(self.d, name + ".wav")
        write_mono(src, x)
        reg = regions_file(self.d, target, **kw)
        jd = os.path.join(self.d, "job_" + name)
        return fd.fit([src], reg, jd), jd

    def test_T1_sine_30_to_60(self):
        x = (0.5 * np.sin(2 * np.pi * 440 * np.arange(30 * SR) / SR)).astype(np.float32)
        r, jd = self.run_fit(x, 60.0)
        a = va.read_frames(r["wav_path"])
        self.assertEqual(len(a), 60 * SR)
        self.assertAlmostEqual(fd.probe_duration(r["wav_path"]), 60.0, places=6)
        self.assertEqual(int((np.abs(a.astype(np.int32)) >= 32735).sum()), 0)
        self.assertEqual(r["tempo"], float(fd.CFG.get("tempo_min", 0.90)))  # 짧으면 하한(2026-11-27부터 1.0)
        self.assertGreater(r["tail_silence_sec"], 20)  # 쉼이 없으니 끝 무음

    def test_T2_70_to_60_speeds_up(self):
        r, _ = self.run_fit(speechlike(70), 60.0)
        self.assertTrue(1.05 <= r["tempo"] <= 1.17, r["tempo"])
        self.assertEqual(r["total_samples"], 60 * SR)

    def test_speech_fill_uses_gaps(self):
        r, _ = self.run_fit(speechlike(40), 52.0)  # 30% 부족: 1.0배여도 쉼 상한(3초) 안에서 채워짐
        self.assertEqual(r["tempo"], float(fd.CFG.get("tempo_min", 0.90)))
        self.assertGreater(r["gaps"], 20)
        self.assertEqual(r["tail_silence_sec"], 0.0)
        self.assertLessEqual(r["add_per_gap_sec"]["max"], 3.0)

    def test_T4_two_gaps_tail_allowed(self):
        x = np.concatenate([np.zeros(int(0.3 * SR)), 0.4 * np.ones(int(3 * SR)), np.zeros(int(0.5 * SR)),
                            0.4 * np.ones(int(3 * SR)), np.zeros(int(0.5 * SR)), 0.4 * np.ones(int(3 * SR))]).astype(np.float32)
        tgt = round(len(x) / SR * 1.2, 3)
        r, _ = self.run_fit(x, tgt)
        self.assertTrue(any("3개 미만" in n for n in r["notes"]), r["notes"])
        self.assertEqual(r["total_samples"], int(round(tgt * SR)))

    def test_T5_idempotent(self):
        x = speechlike(20, seed=3)
        r1, _ = self.run_fit(x, 26.5, name="p")
        r2, _ = self.run_fit(x, 26.5, name="q")
        self.assertEqual(fd.sha256_file(r1["wav_path"]), fd.sha256_file(r2["wav_path"]))

    def test_T7_clip_guard(self):
        x = speechlike(10, amp=0.999)
        r, _ = self.run_fit(x, 11.0)
        self.assertLessEqual(r["dub_peak_db"], -0.99)
        a = va.read_frames(r["wav_path"]).astype(np.float64) / 32768
        self.assertEqual(int((np.abs(a) > 0.999).sum()), 0)

    def test_T17_T18_regions_keep_original(self):
        rng = np.random.default_rng(7)
        orig = (0.3 * rng.standard_normal((20 * SR, 2))).astype(np.float32)
        op = os.path.join(self.d, "orig.wav")
        write_stereo(op, orig)
        r, jd = self.run_fit(speechlike(12), 20.0, intro=1.5, outro=4.0, original=op)
        a = va.read_frames(r["wav_path"])
        o = fd.decode_stereo_s16(op)
        b1, b2 = int(1.5 * SR), int(16 * SR)
        self.assertEqual(len(a), 20 * SR)
        self.assertEqual(hashlib.sha256(a[:b1].tobytes()).digest(), hashlib.sha256(o[:b1].tobytes()).digest())
        self.assertEqual(hashlib.sha256(a[b2:].tobytes()).digest(), hashlib.sha256(o[b2:20 * SR].tobytes()).digest())
        # 낭독 시작·끝 페이드. 디지털 무음 가드(2026-11-29)가 0 구간을 들리지 않는 잡음으로 채우므로 ±32 LSB까지 허용
        self.assertLessEqual(abs(int(a[b1][0])), 32)
        self.assertLessEqual(abs(int(a[b2 - 1][0])), 32)
        self.assertEqual(fd.zero_runs(a, int(0.010 * SR)), [])  # 어디에도 10ms 넘는 완전한 0 없음
        self.assertEqual([c["id"] for c in va.riff_chunks(r["wav_path"])], ["fmt ", "data"])

    def test_lock_blocks_second_run(self):
        jd = os.path.join(self.d, "locked")
        os.makedirs(os.path.join(jd, ".lock"))
        with self.assertRaises(RuntimeError):
            with fd.JobLock(jd):
                pass


class PureTests(unittest.TestCase):
    def test_noise_floor_still_finds_gaps(self):
        """잡음 바닥(-30dB)이 있는 원본도 쉼을 찾는다 (2026-11-27 영어 실측 사례)."""
        rng = np.random.default_rng(1)
        x = speechlike(20.0, amp=0.5)
        x = x + (rng.standard_normal(len(x)) * 10 ** (-30 / 20) / 3).astype(np.float32)
        self.assertEqual(len(fd.find_gaps(x, thr_db=-35.0)), 0)
        thr = fd.gap_threshold_db(x)
        self.assertTrue(-35.0 < thr <= -20.0, thr)
        self.assertGreaterEqual(len(fd.find_gaps(x, thr_db=thr)), 10)
        clean = speechlike(20.0, amp=0.5)
        self.assertEqual(fd.gap_threshold_db(clean), -35.0)

    def test_room_tone_length_and_continuity(self):
        seg = np.linspace(-0.01, 0.01, 1000, dtype=np.float32)
        r = fd.room_tone(seg, 4321)
        self.assertEqual(len(r), 4321)
        self.assertLess(float(np.abs(np.diff(r)).max()), 0.001)  # 뒤집어 이어 붙여 튀는 곳 없음
        self.assertEqual(len(fd.room_tone(np.zeros(0, np.float32), 10)), 10)

    def test_allocate_exact_and_capped(self):
        a, left = fd.allocate(1000, [1, 1, 1, 7], 400)
        self.assertEqual(int(a.sum()) + left, 1000)
        self.assertLessEqual(int(a.max()), 400)
        a, left = fd.allocate(10, [1, 1], 3)
        self.assertEqual((int(a.sum()), left), (6, 4))

    def test_duration_parse(self):
        self.assertEqual(nm.parse_duration("10:47"), 647.0)
        self.assertEqual(nm.parse_duration("642.167"), 642.167)
        self.assertEqual(nm.parse_duration("9분 12초"), 552.0)
        self.assertEqual(nm.parse_duration("1:02:03"), 3723.0)
        self.assertEqual(nm.parse_duration("07:29"), 449.0)
        self.assertEqual(nm.parse_duration("647초"), 647.0)
        with self.assertRaises(ValueError):
            nm.parse_duration("abc")

    def test_title_match(self):
        names = ["EP01", "겨울 숲의 비밀", "두 번째 이야기"]
        self.assertEqual(nm.match_title("EP 01", names)["folder"], "EP01")
        self.assertEqual(nm.match_title("겨울숲의비밀", names)["method"], "normalized")
        self.assertEqual(nm.match_title("겨울 숲", names)["folder"], "겨울 숲의 비밀")
        self.assertEqual(nm.match_title("EP 01", ["EP 01", "EP01"])["status"], "matched")  # 원문 일치 우선
        self.assertEqual(nm.match_title("ep-01", ["EP 01", "EP01"])["status"], "ask")
        self.assertEqual(nm.match_title("전혀 다른 제목", names)["status"] in ("ask", "none"), True)

    def test_lang_filename(self):
        self.assertEqual(nm.lang_info("English (영어)")["file"], "English영어.wav")
        self.assertEqual(nm.lang_info("Traditional Chinese (중국어 번체)")["file"], "TraditionalChinese중국어번체.wav")
        self.assertEqual(nm.lang_info("Japanese")["file"], "Japanese일본어.wav")
        self.assertEqual(nm.lang_info("ja")["file"], "Japanese일본어.wav")
        self.assertIsNone(nm.lang_info("Klingon"))

    def test_srt_bounds(self):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "a.srt")
        with open(p, "w", encoding="utf-8") as f:
            f.write("1\n00:00:12,000 --> 00:00:20,000\nhi\n\n2\n00:10:40,000 --> 00:10:42,167\nbye\n")
        self.assertEqual(nm.srt_bounds(p)[:2], (12.0, 642.167))
        shutil.rmtree(d)


class TestDigitalSilenceGuard(unittest.TestCase):
    """2026-11-29: 완전한 디지털 무음이 길면 유튜브 오디오 트랙 처리 실패 -> 어느 영상이든 남기지 않는다."""

    def _frames(self):
        rng = np.random.default_rng(1)
        x = np.round(rng.standard_normal((SR * 3, 2)) * 3000).astype("<i2")
        x[SR // 2: SR] = 0          # 0.5초 디지털 무음
        x[2 * SR: 2 * SR + 96] = 0  # 2ms (가드 기준 10ms 미만 -> 그대로)
        return x

    def test_long_zero_runs_filled_sound_untouched(self):
        x = self._frames()
        y, n = fd.guard_digital_silence(x, "dub")
        self.assertEqual(n, SR // 2)
        self.assertEqual(fd.zero_runs(y, int(0.010 * SR)), [])
        mask = np.ones(len(x), bool); mask[SR // 2: SR] = False
        self.assertTrue(np.array_equal(x[mask], y[mask]))  # 소리가 있는 샘플은 그대로
        self.assertLess(np.abs(y[SR // 2: SR].astype(np.int32)).max(), 64)  # 들리지 않는 수준

    def test_deterministic(self):
        x = self._frames()
        a, _ = fd.guard_digital_silence(x, "outro")
        b, _ = fd.guard_digital_silence(x, "outro")
        self.assertTrue(np.array_equal(a, b))

    def test_no_zero_runs_no_change(self):
        rng = np.random.default_rng(2)
        x = np.round(rng.standard_normal((SR, 2)) * 3000).astype("<i2")
        x[x == 0] = 1
        y, n = fd.guard_digital_silence(x, "intro")
        self.assertEqual(n, 0)
        self.assertTrue(np.array_equal(x, y))


if __name__ == "__main__":
    unittest.main()
