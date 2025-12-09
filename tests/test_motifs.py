# tests/test_motifs.py
from bio.motifs import MotifDetector

def test_motif_detector_basic():
    det = MotifDetector()
    seq = "ATGCGTATGCGT"
    idxs = det.find_motif(seq, "ATG")
    assert idxs == [0, 6]

    # IUPAC 'N' matches any base
    idxs_n = det.find_motif(seq, "ATN")
    assert idxs_n == [0, 6]
