import pandapower as pp
import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from defElements import defineElements, Inverter
from BESS import *
from pandapower.plotting import simple_plot

class PlotFrame:
    def __init__(self, parent):
        self.N = 500                            # Anzahl der Berechnungspunkte

        net = pp.create_empty_network()     # create empty net
        defineElements(net)                 # define custimized cables, transformers
        inv = Inverter(S_mva=4.39, U_kV=0.69, eta_n=0.987, cosphi_max=0.5, P_DCn = 3*1.411, N=self.N)        # Berechnet alle Arbeitspunkte für einen Umrichter
        self.S_U = inv.S_U                       # Leistungspunkte, die vom Umrichter angefahren werden können

        createGBD(net, Ik=25e3,  units=12)
        #simple_plot(net, show_plot=True, ext_grid_size=3.0, trafo_size=3.0, plot_loads=True, bus_size = 0.5)
        
        res_trafo_, res_trafo3w_, res_bus_, res_line_ = calcBESS(self.S_U, net)

        N = len(res_trafo_)
        self.p_hv_ = np.zeros(N)
        self.q_hv_ = np.zeros(N)
        self.p_lv_ = np.zeros(N)
        self.q_lv_ = np.zeros(N)
        self.loading_T_HV_ = np.zeros(N)
        self.v_lv_ = np.zeros(N)
        self.i_lv_ = np.zeros(N)
        self.loading_line0_ = np.zeros(N)
        self.loading_line_ = np.zeros(N)
        self.loading_T_PCS_ = np.zeros(N)
        self.loss_tot_ = np.zeros(N)
        for k in range(0,N):
                res_trafo = res_trafo_[k]
                p_hv = res_trafo.iloc[0]["p_hv_mw"]
                q_hv = res_trafo.iloc[0]["q_hv_mvar"]
                p_lv = res_trafo.iloc[0]["p_lv_mw"]
                q_lv = res_trafo.iloc[0]["q_lv_mvar"]
                loading_T_HV = res_trafo.iloc[0]["loading_percent"]
                v_lv = res_trafo.iloc[0]["vm_lv_pu"]
                i_lv = res_trafo.iloc[0]["i_lv_ka"]
                res_line = res_line_[k]
                loading_line0 = res_line.iloc[0]["loading_percent"]
                loading_line = res_line.iloc[3]["loading_percent"]
                res_trafo3w = res_trafo3w_[k]
                loading_T_PCS = res_trafo3w.iloc[1]["loading_percent"]
                loss_tot = res_trafo.iloc[0]["pl_mw"]                           # Verlust HV-Trafo
                loss_tot = loss_tot + res_line.iloc[0]["pl_mw"]             # Verlust MS-Kabel 0
                loss_tot = loss_tot + res_line.iloc[1]["pl_mw"]             # Verlust MS-Kabel 1
                trafo3w_idx = net.trafo3w.index.tolist()
                for i in trafo3w_idx:
                    loss_tot = loss_tot + res_line.iloc[i+2]["pl_mw"]             # Verlust MS-Kabel
                    loss_tot = loss_tot + res_trafo3w.iloc[i]["pl_mw"]          # Verlust PCS-Trafo
                    loss_tot = loss_tot + 2*np.abs(np.real(self.S_U[k]))*0.013               # Verlust Umrichter
                    
                self.p_hv_[k] = p_hv
                self.q_hv_[k] = q_hv
                self.p_lv_[k] = -p_lv 
                self.q_lv_[k] = -q_lv 
                self.loading_T_HV_[k] = loading_T_HV
                self.v_lv_[k] = v_lv
                self.i_lv_[k] = i_lv
                self.loading_line0_[k] = loading_line0
                self.loading_line_[k] = loading_line
                self.loading_T_PCS_[k] = loading_T_PCS
                self.loss_tot_[k] = loss_tot

        self.fig, (ax1, ax2) = plt.subplots(nrows=1, ncols=2)
        ax1.plot(self.p_hv_, self.q_hv_, label="HS-Schiene", color="red", linewidth=1)
        ax1.plot(self.p_lv_, self.q_lv_, label="MS-Schiene", color="blue", linewidth=1)
        hh = net.trafo3w.index.tolist()
        ax1.set_title(f"GBD mit {len(hh):.0f} Batterieeinheiten")
        ax2.plot(np.real(self.S_U), np.imag(self.S_U), color="darkorange", linewidth=1)
        ax2.set_title("P/Q-Diagramm eines Umrichtern")
        self.point1, = ax1.plot(self.p_hv_[0], self.q_hv_[0], color="red", marker="o")
        self.point2, = ax2.plot(np.real(self.S_U[0]), np.imag(self.S_U[0]), color="darkorange", marker="o")
        self.point3, = ax1.plot(self.p_lv_[0], self.q_lv_[0], color="blue", marker="o")
        self.text = ax1.text(0.4, 0.62, "", transform=ax1.transAxes, bbox=dict(facecolor="yellow", alpha=0.5, edgecolor="black"))
        self.text2 = ax2.text(0.4, 0.62, "", transform=ax2.transAxes, bbox=dict(facecolor="yellow", alpha=0.5, edgecolor="black"))

        ax1.set_xticks([-120, -100, -80, -60, -40, -20, 0, 20, 40, 60, 80, 100, 120])
        ax1.set_yticks([-120, -100, -80, -60, -40, -20, 0, 20, 40, 60, 80, 100, 120])
        ax1.set_xlim([-140,140])
        ax1.set_ylim([-140,140])
        
        phi = np.acos(0.925)
        x1 = 150*np.cos(phi)
        y1 = 150*np.sin(phi)
        ax1.plot([0,-x1],[0, -y1], color='gray', linewidth=1, label="cosphi=0.925")
        ax1.plot([0,-x1],[0, y1], color='gray', linewidth=1)
        
        ax1.set_aspect("equal")
        ax1.set_xlabel("P [MW]")
        ax1.set_ylabel("Q [MVAr]")
        ax1.grid()
        ax1.axvline(0, color="gray", linewidth=2, linestyle="-", zorder=0)
        ax1.axhline(0, color="gray", linewidth=2, linestyle="-", zorder=0)
        ax1.legend()

        ax2.set_aspect("equal")
        ax2.set_xlabel("P [MW]")
        ax2.set_ylabel("Q [MVAr]")
        ax2.set_xticks([np.min(np.real(self.S_U)), 0, np.max(np.real(self.S_U))])
        ax2.set_yticks([np.min(np.imag(self.S_U)), 0, np.max(np.imag(self.S_U))])
        ax2.grid()
        for label in ax2.get_xticklabels():
            label.set_rotation(90)


        # Canvas
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        

    def update_point(self, ind):
        p_hv = self.p_hv_[ind]
        q_hv = self.q_hv_[ind]
        p_lv = self.p_lv_[ind]
        q_lv = self.q_lv_[ind]
        
        self.point1.set_data([p_hv], [q_hv])
        self.point3.set_data([p_lv], [q_lv])

        str =f"P_HV = {p_hv:.2f} MW\nQ_HV = {q_hv:.2f} MVar\n"
        cosphi=np.cos(np.atan(q_hv/p_hv))
        str = str + f"cosphi = {cosphi:.3f}\nloading Trafo HV = {self.loading_T_HV_[ind]:.0f}%\n\n"
        str = str + f"V_LV = {self.v_lv_[ind]*21.0:.2f} kV\nI_LV = {self.i_lv_[ind]:.2f} kA\n\n"
        str = str + f"loading line0 = {self.loading_line0_[ind]:.0f}%\n"
        str = str + f"loading line = {self.loading_line_[ind]:.0f}%\nloading Trafo PCS = {self.loading_T_PCS_[ind]:.0f}%\n"
        str = str + f"P_lossTot = {self.loss_tot_[ind]:.2f} MW"
        self.text.set_text(str)
        x_val = np.real(self.S_U[ind])
        y_val = np.imag(self.S_U[ind])
        self.point2.set_data([x_val], [y_val])
        str = f"P = {x_val:.2f} MW\nQ = {y_val:.2f} MVar" 
        self.text2.set_text(str)
        self.canvas.draw_idle()

        
class ControlFrame(tk.Frame):
    """GUI-Steuerelemente"""

    def __init__(self, parent, plot_frame):
        super().__init__(parent)
        self.plot_frame = plot_frame

        self.slider = tk.Scale(
            self,
            from_=0,
            to=self.plot_frame.N-1,
            resolution=1,
            orient=tk.HORIZONTAL,
            label="",
            command=self.on_slider_change
        )
        self.slider.set(0)
        self.slider.pack(fill=tk.X, padx=5, pady=5)

        self.pack(fill=tk.X)


    def on_slider_change(self, ind):
        self.plot_frame.update_point(int(ind))


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("")
        self.geometry("800x600")

        self.plot_frame = PlotFrame(self)

        self.controls = ControlFrame(self, self.plot_frame)

        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def on_close(self):
        plt.close("all")   # schließt alle Figures
        self.quit()        # beendet mainloop
        self.destroy()     # zerstört Tk-Objekt

if __name__ == "__main__":
    app = App()
    app.mainloop()
