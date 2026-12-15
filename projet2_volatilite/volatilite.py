# Volatilité historique : prix -> rendements -> volatilité journalière -> volatilité annuelle

prix = [100, 102, 101, 104, 99, 101]

def rendements(prix):
  resultat = []
  for i in range(1, len(prix)):
    resultat.append((prix[i] - prix[i-1])/prix[i-1])
  return resultat

def volatilite(rends):
  mean = sum(rends) / len(rends)
  total = 0
  for r in rends:
    total = total + (r-mean)**2
  variance = total / (len(rends)-1)
  vol_jour = variance ** 0.5
  return vol_jour

def volatilite_annuelle(rends):
  vol_annuelle = volatilite(rends) * (252 ** 0.5)
  return vol_annuelle

print(volatilite_annuelle(rendements(prix)))
#print(volatilite_annuelle([0.02, -0.01, 0, 0.03, -0.04]))
