# Data gejala dari user
gejala = ["G1", "G2"]

# Rule Forward Chaining
if "G1" in gejala and "G2" in gejala:
    hasil = "Kerusakan pada sistem bahan bakar"
elif "G3" in gejala and "G5" in gejala:
    hasil = "Kerusakan pada CVT atau mesin"
elif "G4" in gejala:
    hasil = "Injektor kotor"
elif "G1" in gejala and "G3" in gejala:
    hasil = "Busi atau aki lemah"
else:
    hasil = "Kerusakan tidak diketahui"

print("Diagnosa:", hasil)