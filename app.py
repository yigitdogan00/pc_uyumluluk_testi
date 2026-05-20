from flask import Flask, render_template, request

app = Flask(__name__)

# İşlemciler ve güç değerleri
ISLEMCILER = {
    "AMD RYZEN 5 5600": 65,
    "AMD RYZEN 7 7800X3D": 95    
}

# Ekran Kartları ve güç değerleri
EKRAN_KARTLARI = {
    "AMD RX 9060 XT": 70,
    "NVIDIA RTX 4090": 100
}

@app.route("/", methods=["GET", "POST"])
def ana_sayfa():
    sonuc = "" 
    
    if request.method == "POST":
        secilen_cpu = request.form.get("cpu")
        secilen_gpu = request.form.get("gpu")
        
        
        if secilen_cpu and secilen_gpu:
            cpu_puani = ISLEMCILER[secilen_cpu]
            gpu_puani = EKRAN_KARTLARI[secilen_gpu]
            
            if gpu_puani - cpu_puani > 20:
                sonuc = f"Darboğaz Riski Var! {secilen_cpu}, {secilen_gpu} için biraz zayıf kalıyor."
            else:
                sonuc = f"Tebrikler! {secilen_cpu} ve {secilen_gpu} gayet uyumlu ve dengeli görünüyor."
        else:
            sonuc = "Lütfen hem işlemci hem de ekran kartı seçiniz!"
            
    return render_template("index.html", cpu_listesi=ISLEMCILER, gpu_listesi=EKRAN_KARTLARI, sonuc=sonuc)

if __name__ == "__main__":
    app.run(debug=True)