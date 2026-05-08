import pandapower as pp
import numpy as np

def createGBD(net, Ik=25e3, units=12):
    # create grid and hv transformer
    b_hv = pp.create_bus(net, vn_kv=400., name="HV")
    b_dmv = pp.create_bus(net, vn_kv=21.0, name="Drossel MV")
    b_mv = pp.create_bus(net, vn_kv=21.0, name="MV")
    pp.create_ext_grid(net, bus=b_hv, vm_pu=1.0, name="Grid Connection")
    pp.create_transformer(net, hv_bus=b_hv, lv_bus=b_dmv, std_type='Trafo 450MVA', name="T_HV")
    
    U_n = 21e3
    I_n = 2800
    Pv = 50e3
    Ik = Ik
    S_n = np.sqrt(3) * U_n * I_n
    Zbase = U_n**2/S_n
    R = Pv/I_n**2
    Z = U_n/np.sqrt(3)/Ik
    X = np.sqrt(Z**2 - R**2)
    #print(R, X, S_n)
    r_pu = R/Zbase
    x_pu = X/Zbase
    pp.create_impedance(net, from_bus=b_dmv, to_bus=b_mv, 
                        r_pu=r_pu, x_pu=x_pu, sn_mva=S_n/1e6, rft_pu=r_pu, xft_pu=x_pu, rtf_pu=r_pu, xtf_pu=x_pu,
                        name="Kurzschlussdrossel")
    b_mv1 = pp.create_bus(net, vn_kv=21.0, name="MS")
    b_mv2 = pp.create_bus(net, vn_kv=21.0, name="MS")
    pp.create_line(net, from_bus=b_mv, to_bus=b_mv1, length_km=0.8, name="Line",std_type="N2XS(F)2Y Earth 4x400mm2")
    pp.create_line(net, from_bus=b_mv, to_bus=b_mv2, length_km=0.8, name="Line",std_type="N2XS(F)2Y Earth 4x400mm2")
    # create the BESS units
    f1 = 5
    f2 = 5
    if units==11:
        f1=5
        f2=6
    if units==12:
        f1=6
        f2=6
    for i in range(0,f1):
        b_ms0 = pp.create_bus(net, vn_kv=21.0)
        b_lv0a = pp.create_bus(net, vn_kv=0.69)
        b_lv0b = pp.create_bus(net, vn_kv=0.69)
        pp.create_line(net, from_bus=b_mv1, to_bus=b_ms0, length_km=0.050, name="Line",std_type="N2XS(F)2Y Earth 120mm2")
        pp.create_transformer3w(net, hv_bus=b_ms0, mv_bus=b_lv0a, lv_bus=b_lv0b, std_type='PCS Trafo 3W 21kV', name="T01")
        pp.create_load(net, bus=b_lv0a, p_mw=0, q_mvar=0, name="BESS01")
        pp.create_load(net, bus=b_lv0b, p_mw=0, q_mvar=0, name="BESS01")
    for i in range(0,f2):
        b_ms0 = pp.create_bus(net, vn_kv=21.0)
        b_lv0a = pp.create_bus(net, vn_kv=0.69)
        b_lv0b = pp.create_bus(net, vn_kv=0.69)
        pp.create_line(net, from_bus=b_mv2, to_bus=b_ms0, length_km=0.050, name="Line",std_type="N2XS(F)2Y Earth 120mm2")
        pp.create_transformer3w(net, hv_bus=b_ms0, mv_bus=b_lv0a, lv_bus=b_lv0b, std_type='PCS Trafo 3W 21kV', name="T01")
        pp.create_load(net, bus=b_lv0a, p_mw=0, q_mvar=0, name="BESS01")
        pp.create_load(net, bus=b_lv0b, p_mw=0, q_mvar=0, name="BESS01")
    
def calcBESS(S_U, net):
    N = len(S_U)
    
    res_trafo_ = []
    res_trafo3w_ = []
    res_bus_ = []
    res_line_ = []
    loads_idx = net.load.index.tolist()
    for k in range(N):
        su = S_U[k]
        p_mw = np.real(su)
        q_mvar = np.imag(su)
        for i in loads_idx:
            net.load.at[i, "p_mw"] = p_mw
            net.load.at[i, "q_mvar"] = q_mvar
            
        pp.runpp(net, calculate_voltage_angles=True, recycle=None)
        
        # Wirk- und Blindleistung am HV-Trafo, primär- und sekundärseitig        
        res_trafo_.append(net.res_trafo)
        res_trafo3w_.append(net.res_trafo3w)
        res_bus_.append(net.res_bus)
        res_line_.append(net.res_line)


        print(k)

    return res_trafo_, res_trafo3w_, res_bus_, res_line_