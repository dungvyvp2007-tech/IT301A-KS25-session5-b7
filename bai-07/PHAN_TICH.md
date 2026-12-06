PHAN TICH VA THIET KE - VIETCOMBANK TET EXCHANGE CLI

1. INPUT / OUTPUT VA XU LY BAY (EDGE CASES)
Menh gia tien: [500000, 200000, 100000, 50000, 20000, 10000].
Rang buoc so tien hop le: la so nguyen, boi cua 10.000d, nam trong [10.000d, 3.000.000d].
Neu so tien sai (Bay 3), in dung:
  Loi: So tien phai la boi cua 10.000d, tu 10.000d den 3.000.000d

- Chuc nang 1 - Phuong an it to nhat (fewest_notes):
  + Input: So tien hop le (boi 10.000, tu 10.000 den 3.000.000).
  + Output thuong: In "Doi: <k> to <menh_gia>, ..." (bo qua menh gia 0 to); luu ban ghi vao lich su phien.
  + Bay 3 (So tien sai): In thong bao loi so tien sai, khong ghi lich su.

- Chuc nang 2 - So cach doi (menu phu: 1. Giai phap 1, 2. Giai phap 2):
  + Input: Lua chon giai phap (1 hoac 2), so tien hop le.
  + Output thuong: In "Co <k> cach doi <tien>."
  + Bay 1 (Truong hop co so):
      10.000d -> 1 cach (1 to 10.000d).
      20.000d -> 2 cach (1 to 20.000d; 2 to 10.000d).
  + Bay 2 (Khong trung thu tu): Duyet menh gia theo thu tu co dinh (tu lon den be hoac tung menh gia) nen 20.000 + 10.000 va 10.000 + 20.000 chi tinh la 1 cach.
  + Bay 4 (So lon 3.000.000d): Tra ve 393.119 cach; Giai phap 2 chay duoi 1 giay, khong RecursionError, khong tang sys.setrecursionlimit().
  + Bay 5 (Menu phu sai): In dung "Lua chon khong hop le."

- Chuc nang 3 - Lich su doi trong phien:
  + Input: Khong can input.
  + Output thuong: Liet ke cac lan doi it to nhat trong phien; neu chua co thi in "Chua co luot doi nao."

- Chuc nang 4 - Do so sanh hai giai phap:
  + Input: Khong can input (do voi 500.000d, 1.000.000d, 1.500.000d).
  + Output: In bang thoi gian (ms) cua Giai phap 1 va Giai phap 2.

- Chuc nang 5 - Thoat:
  + Thoat vong lap chuong trinh an toan.

- Bay 5 (Menu chinh sai):
  + Nhap khac 1..5 -> In dung:
    Lua chon khong hop le, vui long nhap so tu 1 den 5.

2. LUONG CHUONG TRINH (CAC BUOC THUC THI)
- Khoi tao danh sach lich su phien rong: history = [].
- Lap menu chinh (1..5):
  + Chon 1: Doc so tien -> validate -> tinh fewest_notes bang de quy tren danh sach menh gia (khong dung vong lap) -> dinh dang chuoi -> append vao history -> in ket qua.
  + Chon 2: Doc lua chon giai phap (1 hoac 2). Neu sai -> in "Lua chon khong hop le.". Doc so tien -> validate -> goi count_ways_v1 hoac count_ways_v2 -> in "Co <k> cach doi <tien>.".
  + Chon 3: Neu history rong -> in "Chua co luot doi nao.", nguoc lai in cac muc da doi.
  + Chon 4: Chay do thoi gian voi 500.000d, 1.000.000d, 1.500.000d cho v1 va v2 -> in bang.
  + Chon 5: Thoat chuong trinh.
  + Khac: In "Lua chon khong hop le, vui long nhap so tu 1 den 5."

3. HAI GIAI PHAP DEM SO CACH DOI & PHAN TICH DO CHAM CUA GIAI PHAP 1
- Giai phap 1 (count_ways_v1 - De quy thuan tuy theo chi so menh gia):
  + Y tuong: Tai vi tri menh gia `idx` va so tien con lai `rem`:
      Neu `rem == 0`: tra ve 1.
      Neu `rem < 0` hoac `idx == len(DENOMS)`: tra ve 0.
      Tra ve: count_v1(idx, rem - DENOMS[idx]) + count_v1(idx + 1, rem).
  + Ma gia:
      def ways_v1(idx, rem):
          if rem == 0: return 1
          if rem < 0 or idx == len(DENOMS): return 0
          return ways_v1(idx, rem - DENOMS[idx]) + ways_v1(idx + 1, rem)
  + Cay loi goi minh hoa voi 50.000d (rut gon cac nhanh nho):
      ways_v1(0=500k, 50k)
        |-- bo 500k -> ways_v1(1=200k, 50k)
        |     |-- bo 200k -> ways_v1(2=100k, 50k)
        |     |     |-- bo 100k -> ways_v1(3=50k, 50k)
        |     |     |     |-- dung 1 to 50k -> ways_v1(3=50k, 0) = 1
        |     |     |     |-- bo 50k -> ways_v1(4=20k, 50k)
        |     |     |           |-- dung 20k -> ways_v1(4=20k, 30k) -> ...
        |     |     |           |-- bo 20k -> ways_v1(5=10k, 50k) -> 5 to 10k = 1
        |     |     |-- dung 100k -> rem < 0 -> 0
        |     |-- dung 200k -> rem < 0 -> 0
        |-- dung 500k -> rem < 0 -> 0
  + Vi sao Giai phap 1 cham: Khong luu ket qua trung gian (memoization). Cung mot trang thai `(idx, rem)` (vi du `(4, 20000)` hoac `(5, 20000)`) bi tinh lap lai rat nhieu lan qua cac nhanh khac nhau, lam so loi goi tang theo ham mu khi so tien tang len 1.500.000d - 3.000.000d.

- Giai phap 2 (count_ways_v2 - Quy hoach dong 1 chieu theo tung menh gia):
  + Y tuong: Goi `dp[s]` la so cach doi thanh so tien `s` (tinh theo don vi 10.000d de mang nho va nhanh). Khoi tao `dp[0] = 1`, cac `dp[s] = 0`. Duyet tung menh gia `d`, cap nhat `dp[s] += dp[s - d]` voi `s` tu `d` den `target`.
  + Ma gia:
      dp = [0] * (target + 1)
      dp[0] = 1
      for d in DENOMS:
          for s in range(d, target + 1):
              dp[s] += dp[s - d]
      return dp[target]

4. SO SANH 5 TIEU CHI & SO DO CHUC NANG 4
Bang so do (don vi ms; gia tri thuc te tuy thuoc CPU/Python runtime):
  so tien      | giai phap 1 (ms) | giai phap 2 (ms)
  500.000d     | ~1.0             | ~0.03
  1.000.000d   | ~16.2            | ~0.06
  1.500.000d   | ~108.2           | ~0.09

So sanh 5 tieu chi:
  1) Toc do: Giai phap 2 nhanh hon hang tram den hang nghin lan khi so tien lon (tinh 3.000.000d duoi 1 giay).
  2) Bo nho phu: Giai phap 1 ton O(amount / min_denom) cho call stack; Giai phap 2 ton O(amount / min_denom) cho mang dp (voi 3.000.000d chi 300 phan tu don vi 10k).
  3) Do sau de quy: Giai phap 1 co do sau toi da ~300 khung (neu tinh theo don vi 10k) nhung so nhanh no bung lon; Giai phap 2 co do sau de quy = 0 (khong de quy).
  4) Do de doc: Giai phap 1 rat de hieu ve mat tu duy de quy; Giai phap 2 ngan gon, chuan bai toan coin change.
  5) Phu hop boi canh: Giai phap 2 phu hop nhat cho van hanh quầy giao dich vi phan hoi tuc thi (duoi 1 giay) cho moi muc toi da 3.000.000d, khong lo tre ngan hang.

Lua chon: Chon Giai phap 2 lam giai phap chuan cho quầy Vietcombank vi dam bao toc do on dinh, khong de quy sau va dap ung yeu cau 3.000.000d trong duoi 1 giay.