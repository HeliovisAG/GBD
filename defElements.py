import pandapower as pp
import numpy as np

class Inverter:
    def __init__(self, S_mva=2*4.39, U_kV=0.69, eta_n=0.987, cosphi_max=0.5, P_DCn=4*2.073, N=1000):
        '''
        Erstellt ein Umrichter Objekt für eine Batterieeinheit
        S_mva       Nennscheinleistung in MVA
        U           Fixe Ausgangsspannung in kV
        eta_n       Wirkungsgrad bei Nennleistung
        cosphi_max  max. cosphi
        P_DCn       max. Eingangs DC-Leistung in MW
        N           Anzahl der Leistungspunkte

        S_U = P_U + 1j*Q_U
            P_U         max. Wirkleistung, die angefahren werden kann (N Werte)
            Q_U         max. Blindleistung, die angefahren werden kann (N Werte)
        '''
        Sn = S_mva             # Nennscheinleistung der Umrichter
        U = U_kV
        eta_n = eta_n
        cosphi_max = cosphi_max
        
        # Begrenzungen einfügen
        if P_DCn*eta_n < Sn:
            P_Umax = P_DCn*eta_n
        else:
            P_Umax = Sn
        Q_Umax = Sn*np.sin(np.acos(cosphi_max))

        # Maximalwerte der Wirk- und Blindleistung die vom Umrichter angefahren werden können
        alpha = np.linspace(0, 2*np.pi, N)
        hh = Sn * np.exp(1j*alpha)
        i = hh.imag >= Q_Umax 
        hh[i] = hh[i].real + 1j*Q_Umax 
        i = hh.imag <= -Q_Umax
        hh[i] = hh[i].real - 1j*Q_Umax
        i = hh.real >= P_Umax
        hh[i] = P_Umax + 1j*hh[i].imag
        i = hh.real <= -P_Umax
        hh[i] = -P_Umax + 1j*hh[i].imag
        self.S_U = hh.real + 1j * hh.imag


def defineElements(net):
    #### Kabel definieren
    A=120e-6                        # Querschnitt in m2
    sigma20 = 5.8e7                 # El. Leitfähigkeit von Cu bei 20°C in 1/Ohm m
    alpha = 3.93e-4                 # Temperaturkoeffizient von Cu
    T = 30                          # Leitertemperatur
    R20 = 1/sigma20/A               # Widerstand in Ohm/m bei 20°C
    R_DC = R20*(1-alpha*(T-20))
    R_AC = R_DC * 1.03              # Skin- und Proximity Effekt mit 3% angenommen
    #print(R_AC*1000)
    pp.create_std_type(
        net, 
        {
        "r_ohm_per_km": R_AC*1000,
        "x_ohm_per_km": 0.1068,
        "c_nf_per_km": 323,
        "max_i_ka": 0.371*0.87*0.75,                    # Stromtragfähigkeit in kA, Luft, 30°C, 3-Bündel, 2 System nebeneinander, 3 Pritschen übereinander
        "endtemp_degree": 90.0,
        },
        name="N2XS(F)2Y Earth 120mm2",element = "line"
    )

    A=1200e-6                        # Querschnitt in m2
    sigma20 = 5.8e7                 # El. Leitfähigkeit von Cu bei 20°C in 1/Ohm m
    alpha = 3.93e-4                 # Temperaturkoeffizient von Cu
    T = 30                          # Leitertemperatur
    R20 = 1/sigma20/A               # Widerstand in Ohm/m bei 20°C
    R_DC = R20*(1-alpha*(T-20))
    R_AC = R_DC * 1.03              # Skin- und Proximity Effekt mit 3% angenommen
    #print(R_AC*1000)
    pp.create_std_type(
        net, 
        {
        "r_ohm_per_km": R_AC*1000/4,
        "x_ohm_per_km": 0.1068,
        "c_nf_per_km": 513.0,
        "max_i_ka": 3*0.680*0.87*0.73,                    # Stromtragfähigkeit in kA, Luft, 30°C, 3-Bündel, 2 System nebeneinander, 3 Pritschen übereinander
        "endtemp_degree": 90.0,
        },
        name="N2XS(F)2Y Earth 3x400mm2",element = "line"
    )

    A=1600e-6                        # Querschnitt in m2
    sigma20 = 5.8e7                 # El. Leitfähigkeit von Cu bei 20°C in 1/Ohm m
    alpha = 3.93e-4                 # Temperaturkoeffizient von Cu
    T = 30                          # Leitertemperatur
    R20 = 1/sigma20/A               # Widerstand in Ohm/m bei 20°C
    R_DC = R20*(1-alpha*(T-20))
    R_AC = R_DC * 1.03              # Skin- und Proximity Effekt mit 3% angenommen
    #print(R_AC*1000)
    pp.create_std_type(
        net, 
        {
        "r_ohm_per_km": R_AC*1000/4,
        "x_ohm_per_km": 0.1068,
        "c_nf_per_km": 513.0,
        "max_i_ka": 4*0.680*0.87*0.73,                    # Stromtragfähigkeit in kA, Luft, 30°C, 3-Bündel, 2 System nebeneinander, 3 Pritschen übereinander
        "endtemp_degree": 90.0,
        },
        name="N2XS(F)2Y Earth 4x400mm2",element = "line"
    )




    A=300e-6                        # Querschnitt in m2
    sigma20 = 5.8e7                 # El. Leitfähigkeit von Cu bei 20°C in 1/Ohm m
    alpha = 3.93e-4                 # Temperaturkoeffizient von Cu
    T = 30                          # Leitertemperatur
    R20 = 1/sigma20/A               # Widerstand in Ohm/m bei 20°C
    R_DC = R20*(1-alpha*(T-20))
    R_AC = R_DC * 1.03              # Skin- und Proximity Effekt mit 3% angenommen
    #print(R_AC*1000)
    pp.create_std_type(
        net, 
        {
        "r_ohm_per_km": R_AC*1000,
        "x_ohm_per_km": 0.1068,
        "c_nf_per_km": 465.5,
        "max_i_ka": 0.724*0.92,                    # Stromtragfähigkeit in kA, Luft, 30°C, 3-Bündel, 2 System nebeneinander, 3 Pritschen übereinander
        "endtemp_degree": 90.0,
        },
        name="N2XS(F)2Y Air 300mm2",element = "line"
    )

    
    A=400e-6                        # Querschnitt in m2
    sigma20 = 5.8e7                 # El. Leitfähigkeit von Cu bei 20°C in 1/Ohm m
    alpha = 3.93e-4                 # Temperaturkoeffizient von Cu
    T = 30                          # Leitertemperatur
    R20 = 1/sigma20/A               # Widerstand in Ohm/m bei 20°C
    R_DC = R20*(1-alpha*(T-20))
    R_AC = R_DC * 1.03              # Skin- und Proximity Effekt mit 3% angenommen
    #print(R_AC*1000)
    pp.create_std_type(
        net, 
        {
        "r_ohm_per_km": R_AC*1000,
        "x_ohm_per_km": 0.1068,
        "c_nf_per_km": 513.0,
        "max_i_ka": 0.829*0.92,                    # Stromtragfähigkeit in kA, Luft, 30°C, 3-Bündel, 2 System nebeneinander, 3 Pritschen übereinander
        "endtemp_degree": 90.0,
        },
        name="N2XS(F)2Y Air 400mm2",element = "line"
    )

    
    A=2000e-6                        # Querschnitt in m2
    sigma20 = 5.8e7                 # El. Leitfähigkeit von Cu bei 20°C in 1/Ohm m
    alpha = 3.93e-4                 # Temperaturkoeffizient von Cu
    T = 30                          # Leitertemperatur
    R20 = 1/sigma20/A               # Widerstand in Ohm/m bei 20°C
    R_DC = R20*(1-alpha*(T-20))
    R_AC = R_DC * 1.03              # Skin- und Proximity Effekt mit 3% angenommen
    #print(R_AC*1000)
    pp.create_std_type(
        net, 
        {
        "r_ohm_per_km": R_AC*1000/4,
        "x_ohm_per_km": 0.1068,
        "c_nf_per_km": 513.0,
        "max_i_ka": 5*0.829*0.92,                    # Stromtragfähigkeit in kA, Luft, 30°C, 3-Bündel, 2 System nebeneinander, 3 Pritschen übereinander
        "endtemp_degree": 90.0,
        },
        name="N2XS(F)2Y Air 5x400mm2",element = "line"
    )



    
    #### PCS Transformator definieren
    sn_mva = 8.780                        # Nennscheinleistung in MVA
    vn_hv_kv = 10.5                     # Nennspannung primärseitig in kV
    vn_lv_kv = 0.69                     # Nennspannung sekundärseitig in kV
    vk_percent = 7.5                    # relative Kurzschlussspannung in %
    psc_kw = 64                         # Kurzschlussverluste in kW
    p0_kw = 4.75                        # Leerlaufverluste in kW
    shift_degree = 11*30                # Phasenverschiebung der Spannung über den Trafo
    vector_group = "Dyn11yn11" 
    vkr_percent = psc_kw/(sn_mva*1000) * 100      # Realteil der relativen Kurzschlussspannung in %
    i0_percent = p0_kw/(sn_mva*1000) * 100        # relativer Leerlaufstrom in Prozent
    pp.create_std_type(
        net, 
        {
        "sn_mva": sn_mva, 
        "vn_hv_kv": vn_hv_kv,
        "vn_lv_kv": vn_lv_kv,
        "vk_percent": vk_percent,
        "vkr_percent": vkr_percent,
        "pfe_kw": p0_kw,
        "i0_percent": i0_percent,
        "shift_degree": shift_degree,
        "vector_group": "Dyn11yn11",
        }, name='PCS Trafo', element="trafo"
    )

    #### PCS Transformator 3 Wickler definieren
    sn_mva = 8.780                      # Nennscheinleistung in MVA
    vn_hv_kv = 10.5                     # Nennspannung primärseitig in kV
    vn_lv_kv = 0.69                     # Nennspannung sekundärseitig in kV
    vk_percent = 7.5                    # relative Kurzschlussspannung in %
    psc_kw = 64                         # Kurzschlussverluste in kW
    p0_kw = 4.75                        # Leerlaufverluste in kW
    shift_degree = 11*30                # Phasenverschiebung der Spannung über den Trafo
    vector_group = "Dyn11yn11" 
    vkr_percent = psc_kw/(sn_mva*1000) * 100      # Realteil der relativen Kurzschlussspannung in %
    i0_percent = p0_kw/(sn_mva*1000) *100        # relativer Leerlaufstrom in Prozent

    pp.create_std_type(
        net, 
        {
        "sn_hv_mva": sn_mva,
        "sn_mv_mva": sn_mva/2,
        "sn_lv_mva": sn_mva/2,
        "vn_hv_kv": vn_hv_kv,
        "vn_mv_kv": vn_lv_kv,
        "vn_lv_kv": vn_lv_kv,
        "vk_hv_percent": vk_percent,
        "vk_mv_percent": 4,#vk_percent,         # geschätzt
        "vk_lv_percent": 4,#vk_percent,         # geschätzt
        "vkr_hv_percent": vkr_percent,
        "vkr_mv_percent": vkr_percent/2,        # geschätzt
        "vkr_lv_percent": vkr_percent/2,        # geschätzt
        "pfe_kw": p0_kw,
        "i0_percent": i0_percent,
        "shift_mv_degree": shift_degree,
        "shift_lv_degree": shift_degree,
        "vector_group": "Dyn11yn11",
        }, name='PCS Trafo 3W', element="trafo3w"
    )

    #### 85MVA Transformator Theiss definieren
    sn_kw = 85000                        # Nennscheinleistung in kW
    vn_hv_kv = 115.0                     # Nennspannung primärseitig in kV
    vn_lv_kv = 10.5                      # Nennspannung sekundärseitig in kV
    vk_percent = 11.69                   # relative Kurzschlussspannung in %
    psc_kw = 200                         # Kurzschlussverluste in kW
    p0_kw = 200*0.05                     # Leerlaufverluste in kW
    shift_degree = 11*30                 # Phasenverschiebung der Spannung über den Trafo
    vector_group = "Dyn11yn11" 
    vkr_percent = psc_kw/sn_kw*100       # Realteil der relativen Kurzschlussspannung in %
    i0_percent = p0_kw/sn_kw*100         # relativer Leerlaufstrom in Prozent
    pp.create_std_type(
        net, 
        {
        "sn_mva": sn_kw/1000, 
        "vn_hv_kv": vn_hv_kv,
        "vn_lv_kv": vn_lv_kv,
        "vk_percent": vk_percent,
        "vkr_percent": vkr_percent,
        "pfe_kw": p0_kw,
        "i0_percent": i0_percent,
        "shift_degree": shift_degree,
        "vector_group":vector_group,
        }, name='Trafo 85MVA', element="trafo"
    )

    #### 450MVA Transformator Theiss definieren
    sn_kw = 450000                       # Nennscheinleistung in kW
    vn_hv_kv = 400.0                     # Nennspannung primärseitig in kV
    vn_lv_kv = 21.0                      # Nennspannung sekundärseitig in kV
    vk_percent = 13.71                   # relative Kurzschlussspannung in %
    psc_kw = 0.005*sn_kw                  # Kurzschlussverluste in kW
    p0_kw = psc_kw*0.1                     # Leerlaufverluste in kW
    shift_degree = 11*30                 # Phasenverschiebung der Spannung über den Trafo
    vector_group = "YNd11" 
    vkr_percent = psc_kw/sn_kw*100       # Realteil der relativen Kurzschlussspannung in %
    i0_percent = p0_kw/sn_kw*100         # relativer Leerlaufstrom in Prozent
    pp.create_std_type(
        net, 
        {
        "sn_mva": sn_kw/1000, 
        "vn_hv_kv": vn_hv_kv,
        "vn_lv_kv": vn_lv_kv,
        "vk_percent": vk_percent,
        "vkr_percent": vkr_percent,
        "pfe_kw": p0_kw,
        "i0_percent": i0_percent,
        "shift_degree": shift_degree,
        "vector_group":vector_group,
        }, name='Trafo 450MVA', element="trafo"
    )

    #### PCS Transformator 3 Wickler 21 kV definieren
    sn_mva = 8.780                      # Nennscheinleistung in MVA
    vn_hv_kv = 21.0                     # Nennspannung primärseitig in kV
    vn_lv_kv = 0.69                     # Nennspannung sekundärseitig in kV
    vk_percent = 7.5                    # relative Kurzschlussspannung in %
    psc_kw = 64                         # Kurzschlussverluste in kW
    p0_kw = 4.75                        # Leerlaufverluste in kW
    shift_degree = 11*30                # Phasenverschiebung der Spannung über den Trafo
    vector_group = "Dyn11yn11" 
    vkr_percent = psc_kw/(sn_mva*1000) * 100      # Realteil der relativen Kurzschlussspannung in %
    i0_percent = p0_kw/(sn_mva*1000) *100        # relativer Leerlaufstrom in Prozent

    pp.create_std_type(
        net, 
        {
        "sn_hv_mva": sn_mva,
        "sn_mv_mva": sn_mva/2,
        "sn_lv_mva": sn_mva/2,
        "vn_hv_kv": vn_hv_kv,
        "vn_mv_kv": vn_lv_kv,
        "vn_lv_kv": vn_lv_kv,
        "vk_hv_percent": vk_percent,
        "vk_mv_percent": 4,#vk_percent,         # geschätzt
        "vk_lv_percent": 4,#vk_percent,         # geschätzt
        "vkr_hv_percent": vkr_percent,
        "vkr_mv_percent": vkr_percent/2,        # geschätzt
        "vkr_lv_percent": vkr_percent/2,        # geschätzt
        "pfe_kw": p0_kw,
        "i0_percent": i0_percent,
        "shift_mv_degree": shift_degree,
        "shift_lv_degree": shift_degree,
        "vector_group": "Dyn11yn11",
        }, name='PCS Trafo 3W 21kV', element="trafo3w"
    )
