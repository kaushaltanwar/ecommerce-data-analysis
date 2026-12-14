# Interview practice · Hinglish

**Revenue kaise nikala?** Pehle sirf paid orders liye. Har row mein quantity aur price multiply karke sum kiya. 8500 ko 10 orders se divide kiya toh average ₹850 aaya.

**WHERE aur HAVING mein difference?** WHERE se grouping ke pehle cancelled aur refunded rows hata di. GROUP BY customer ke baad HAVING COUNT(*) > 1 se repeat buyers mile.

**Filter ka effect?** A ne January, February aur April mein kharida. Sirf April select karne par A repeat buyer nahi dikhega kyunki us period mein ek order hai.

**Agar ek order mein multiple products ho?** Orders aur order_items tables alag rakho. Revenue line items se nikalo aur order count ke liye COUNT(DISTINCT order_id) use karo. Warna average order value galat ho sakti hai.
