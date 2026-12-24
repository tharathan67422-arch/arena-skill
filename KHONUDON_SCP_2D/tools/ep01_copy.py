"""ชุดก๊อปวาง AI Studio: (ชื่อชุด, VOICE ID, อารมณ์รวมของชุด, รหัสประโยคตามลำดับ)"""
from ep01_voice import lines
_N = [x["id"] for x in lines() if not x["reuse"]]
def _n(sc, v="N01"): return [i for i in _N if i.startswith(f"{sc}_{v}_")]
P = "Pause clearly for about one second at every blank line."
BLOCKS = [
    ("ผู้บรรยาย SC01", "N01", P, _n("SC01")),
    ("ผู้บรรยาย SC02", "N01", "Casual and intimate, an ordinary night that turns slightly odd at the end. "+P, _n("SC02")),
    ("ผู้บรรยาย SC03", "N01", "Controlled tension, quiet observation, slowing down near the end. "+P, _n("SC03")),
    ("ผู้บรรยาย SC04", "N01", "Controlled tension, shorter phrases, alert but restrained. "+P, _n("SC04")),
    ("ผู้บรรยาย SC05", "N01", "Tense and quiet, as if listening to the dark between sentences. "+P, _n("SC05")),
    ("ผู้บรรยาย SC06", "N01", "Held-back dread, never loud. "+P, _n("SC06")),
    ("ผู้บรรยาย SC07", "N01", "Worried, short of breath at first, then quiet and uneasy. "+P, _n("SC07")),
    ("ผู้บรรยาย SC08", "N01", "Low and confidential, very still. "+P, _n("SC08")),
    ("ผู้บรรยาย SC09", "N01", "The most frightening part. Slow, low, counting the steps carefully. "+P, _n("SC09")),
    ("ผู้บรรยาย SC10", "N01", "Tired relief that turns into suspicion. "+P, _n("SC10")),
    ("ผู้บรรยาย SC11", "N01", "Very calm and deliberate. Leave space before the last question. No trailer voice. "+P, _n("SC11")),
    ("มีน ปกติและมืออาชีพ", "V02", "Calm, professional, kind. "+P, ["SC02_V02_001", "SC02_V02_002", "SC03_V02_002", "SC04_V02_001", "SC06_V02_002", "SC07_V02_003"]),
    ("มีน ระแวง", "V02", "Uneasy, quiet, choosing words carefully. "+P, ["SC01_V02_001", "SC03_V02_001", "SC05_V02_002", "SC06_V02_003", "SC10_V02_002", "SC10_V02_003"]),
    ("มีน เร่งด่วน", "V02", "Urgent and afraid, raised voice but never screaming. "+P, ["SC04_V02_002", "SC05_V02_001", "SC07_V02_001", "SC07_V02_002", "SC08_V02_001"]),
    ("มีน กระซิบ", "V02", "Whispering, breath held, terrified of being heard. "+P, ["SC08_V02_002", "SC09_V02_001", "SC09_V02_002", "SC10_V02_001", "SC11_V02_001"]),
    ("เสียงปริศนา", "V05", "Flat, gentle, polite, wrong because it is too calm. Leave a long gap between the two phrases.", _n("SC01", "V05")),
    ("เจ้าหน้าที่วิทยุ", "V06", "Neutral and official, slightly hesitant in the second half. "+P, _n("SC02", "V06")),
    ("ชายบาดเจ็บ", "V07", "Weak, hurt and frightened, short of breath, very quiet. "+P, [i for i in _N if "_V07_" in i]),
    ("ประกาศฉุกเฉิน", "V08", "Neutral and official, no emotion at all. "+P, [i for i in _N if "_V08_" in i]),
    ("พี่ชัย ปกติ", "V09", "Relaxed, teasing, caring. "+P, ["SC02_V09_001", "SC03_V09_001"]),
    ("พี่ชัย ตกใจ", "V09", "Frightened and urgent, trying to protect his partner. "+P, ["SC05_V09_001", "SC05_V09_002", "SC06_V09_001", "SC06_V09_002"]),
    ("พี่ชัย เสียงเลียนแบบบนบันได", "V09", "The same voice but emptied out: flat, slow, no fear, no warmth. It is something copying him.", ["SC09_V09_001"]),
]
