# Regenerates short.out as it was before the repair of section N (see ../repair/CHANGES.md):
# short.py and smallcap.py are run with their one corrected line put back to the original v=(25*t-1)//12.
# recheck.py reads the result. Run from the root of the repository:
#   python3 -I thresholds/ninth_tenth/programs/prerepair.py > thresholds/ninth_tenth/programs/short_prerepair.out
NEW = 'v=128*(t-1)//59  # corrected: largest v with ceil(59v/128)<T'
OLD = 'v=(25*t-1)//12'
SC = open("thresholds/ninth_tenth/programs/smallcap.py").read()
SH = open("thresholds/ninth_tenth/programs/short.py").read()
assert SC.count(NEW) == 1 and SH.count(NEW) == 1
SC = SC.replace(NEW, OLD)
SH = SH.replace(NEW, OLD)
LINE = 'exec(open("thresholds/ninth_tenth/programs/smallcap.py").read())'
assert SH.count(LINE) == 1
exec(SH.replace(LINE, 'exec(SC)'))
