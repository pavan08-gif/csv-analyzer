import pandas as pd
pf = pd.read_csv("students1.csv")
print(pf)
#pf["Average"] = pf.mean(axis=1,numeric_only=True)
pf["Average"] = pf[["Math","Physics","Chemistry"]].mean(axis=1)
#print(pf)
print(pf)
o = pf.sort_values("Average",ascending=False)
#print(pf.sort_values(["Math","Physics"]))
"""
the first priority will be given to maths then physics like that """
p = o.reset_index()
q = p[["Name","Math","Physics","Chemistry","Average"]]
print(p[["Name","Math","Physics","Chemistry","Average"]])
print(q.loc[0])
#q = p[["Name"],["Math"],["Physics"],["Chemistry"]]
#print(q)