# -*- coding: utf-8 -*-
"""Self-check da lógica pura de servo.py. Rode: python test_servo.py"""
import numpy as np
from servo import token_for, _EDF_RE


def test_token_for():
    assert token_for(np.array([0.1, 0.8, 0.1])) == (b"L", "left")
    assert token_for(np.array([0.1, 0.1, 0.8])) == (b"R", "right")
    assert token_for(np.array([0.9, 0.05, 0.05])) == (b"C", "rest")
    assert token_for(np.array([0.4, 0.4, 0.2]))[0] == b"C"   # abaixo do limiar -> centro


def test_edf_re():
    assert _EDF_RE.search("S001R04.edf").groups() == ("S001", "04")
    assert _EDF_RE.search("x/S109R14.EDF").group(1) == "S109"
    assert _EDF_RE.search("notes.txt") is None


if __name__ == "__main__":
    test_token_for()
    test_edf_re()
    print("ok")
