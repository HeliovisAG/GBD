import numpy as np

# Kosten der Kabel Datum 24.04.2026
K_50_10 = 13976.12/901             # Kosten pro m für 50mm2 N2XS(F)2Y 6/10 kV Helu-Kabel
K_120_30 =2377.53/66               # Kosten pro m für 120mm2 N2XS(F)2Y 18/30 kV Helu-Kabel
K_185_30 =1538.46/27               # Kosten pro m für 185mm2 N2XS(F)2Y 18/30 kV Helu-Kabel
K_500_30 = 9454.74/76              # Kosten pro m für 500mm2 N2XS(F)2Y 18/30 kV Helu-Kabel
K_400_20 = 5451.63/66              # Kosten pro m für 400mm2 N2XS(F)2Y 12/20 kV Helu-Kabel
K_185_20 = 2798.82/59               # Kosten pro m für 185mm2 N2XS(F)2Y 12/20 kV Helu-Kabel
K_120_20 = 1818.26/55               # Kosten pro m für 120mm2 N2XS(F)2Y 12/20 kV Helu-Kabel


K = 10          # Anzahl der Batterieeinheiten
L0 = 1200        # Distanz von MS-Anlage in Maschinenhalle (+0m) bis ET-Gebäude

# Variante 1:
# Zuleitung bis ET-Gebäude, dann MS-Verteilung zu den Batterieeinheiten
L = np.linspace(10,K*10,K)      # Distanzen von ET-Gebäude zu den Batterieeinheiten
L_120 = 3*(10+np.sum(L))        # ET-Gebäude zu den Batterieeinheiten
L_120 = L_120 + 3*L0            # Maschinenhalle bis ET-Gebäude für Revisionsversorgung
L_50 = 2*3*40                   # ET-Gebäude bis zu EB-Trafos
L_400 = 2*3*3*L0                # Maschinenhalle bis ET-Gebäude Versorgungsleitung
print(L_50, L_120, L_400)
kosten = L_50*K_50_10+L_120*K_120_20+L_400*K_400_20 
print(kosten)

# Variante 2:
# MS-Verteilung in der Maschinenhalle
L = np.linspace(L0+10,L0+K*10,K)
L_185 = 3*(10+np.sum(L))        # Maschinenhalle bis zu den Batterieeinheiten
L_120 = 3*L0                    # Maschinenhalle bis zum Revisionstrafo
L_50 = 2*3*L0                   # Maschinenhalle bis zu EB-Trafos
print(L_50, L_120, L_185)
kosten = L_50*K_50_10+L_120*K_120_20+L_185*K_185_20 
print(kosten)


