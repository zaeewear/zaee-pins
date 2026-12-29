# kos.sh <poz> <isim> <aralik> <genislik> <ornek>
python3 simp.py $1 $3 42 $PWD/out/$2.npz && python3 smooth4.py out/$2.npz out/$2_t.npz $1 && python3 ren4.py out/$2_t.npz $4 $5 out/$2.png $1
