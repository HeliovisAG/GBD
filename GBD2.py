import pandapower as pp
import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from defElements import defineElements, Inverter
from BESS import *
from pandapower.plotting import simple_plot

N = 500                            # Anzahl der Berechnungspunkte
   
net = pp.create_empty_network()     # create empty net
defineElements(net)                 # define custimized cables, transformers
inv = Inverter(S_mva=4.39, U_kV=0.69, eta_n=0.987, cosphi_max=0.5, P_DCn = 3*1.411, N=N)        # Berechnet alle Arbeitspunkte für einen Umrichter
S_U = inv.S_U                       # Leistungspunkte, die vom Umrichter angefahren werden können

parameters = {"a":(1e6,10),
              "c":(1e6,11),
              "d":(1e6,12)
              }

xt = []
yt = []
fig, ax1 = plt.subplots()
for p in parameters:
    Ik = parameters[p][0]
    units = parameters[p][1]
    for element in pp.pp_elements():
        net[element].drop(net[element].index, inplace=True)
    createGBD(net, Ik=Ik, units=units)
    #simple_plot(net, show_plot=True, ext_grid_size=3.0, trafo_size=3.0, plot_loads=True, bus_size = 0.5)

    ######### calc with all points ############
    p_hv = np.zeros(N)
    q_hv = np.zeros(N)
    for k in range(N):
        su = S_U[k]
        p_mw = np.real(su)
        q_mvar = np.imag(su)
        loads_idx = net.load.index.tolist()
        for i in loads_idx:
            net.load.at[i, "p_mw"] = p_mw
            net.load.at[i, "q_mvar"] = q_mvar
            
        pp.runpp(net, calculate_voltage_angles=True, recycle=None)
        
        # Wirk- und Blindleistung am HV-Trafo, primär- und sekundärseitig        
        p_hv[k] = net.res_trafo.iloc[0]["p_hv_mw"]
        q_hv[k] = net.res_trafo.iloc[0]["q_hv_mvar"]
        #p_lv = net.res_trafo.iloc[0]["p_lv_mw"]
        #q_lv = net.res_trafo.iloc[0]["q_lv_mvar"]

        #print(k)
    hh = net.trafo3w.index.tolist()
    ax1.plot(p_hv, q_hv, label=f"HS-Schiene mit {len(hh):.0f} Batterieeinheiten, Ik={Ik/1000:.0f}kA", linewidth=1)
    
    # Schnittpunkte mit der TOR-D cosphi Gerade
    cosphi = 0.925
    m = np.tan(np.acos(cosphi))   # Steigung der TOR-D cosphi Gerade  
    y_line = m * p_hv
    diff = q_hv - y_line
    idx = np.where(np.sign(diff[:-1]) != np.sign(diff[1:]))[0]
    i=idx[1]            # zweiten Schnittpunkt nehmen
    print(p_hv[i])
    xt.append(p_hv[i])
    yt.append(q_hv[i])
    #ax1.plot(p_hv[i], q_hv[i], "o")

    y_line = 0#m * p_hv
    diff = q_hv - y_line
    idx = np.where(np.sign(diff[:-1]) != np.sign(diff[1:]))[0]
    i=idx[1]            # zweiten Schnittpunkt nehmen
    print(p_hv[i])
    xt.append(p_hv[i])
    yt.append(q_hv[i])



#ax1.set_xticks([-120, -100, -80, -60, -40, -20, 0, 20, 40, 60, 80, 100, 120])
ax1.set_yticks([-120, -100, -80, -60, -40, -20, 0, 20, 40, 60, 80, 100, 120])
ax1.set_xticks(xt)
#ax1.set_yticks(yt)
ax1.set_xlim([-140,140])
ax1.set_ylim([-140,140])
        
phi = np.acos(0.925)
x1 = 130*np.cos(phi)
y1 = 130*np.sin(phi)
ax1.plot([0,-x1],[0, -y1], color='gray', linewidth=1, label="cosphi=0.925")
#ax1.plot([0,-x1],[0, y1], color='gray', linewidth=1)
        
ax1.set_aspect("equal")
ax1.set_xlabel("P [MW]")
ax1.set_ylabel("Q [MVAr]")
for label in ax1.get_xticklabels():
            label.set_rotation(90)
ax1.grid()
ax1.axvline(0, color="gray", linewidth=2, linestyle="-", zorder=0)
ax1.axhline(0, color="gray", linewidth=2, linestyle="-", zorder=0)
ax1.legend()

plt.show()