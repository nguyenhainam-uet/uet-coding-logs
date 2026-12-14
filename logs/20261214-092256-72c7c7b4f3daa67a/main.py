danh_sach_chuoi=input().split()
ket_qua={}
for chuoi in danh_sach_chuoi:
  if chuoi in ket_qua:
    ket_qua[chuoi]+=1
  else:
    ket_qua[chuoi]=1
print(ket_qua)
