\# Qərar jurnalı (ID: 2026201202)



\## 1. Dublikat sətirləri silmək

\- Qərar: tam eyni sətirlər silindi (sifariş: 353, müştəri: 22).

\- Rədd edilən alternativ: dublikatı saxlamaq.

\- Səbəb: dublikat müştəri sətri merge zamanı sifarişləri ikiqat edərək gəliri şişirdərdi.



\## 2. Boş amount sətirlərini silmək

\- Qərar: 182 sətir silindi.

\- Rədd edilən alternativ: medianla doldurmaq.

\- Səbəb: doldurmaq uydurma gəlir yaradardı.



\## 3. Mənfi amount sətirlərini silmək

\- Qərar: 285 sətir silindi.

\- Rədd edilən alternativ: abs() ilə müsbətə çevirmək.

\- Səbəb: qaytarma (refund) ola bilər, ya da işarə səhvi; hansı olduğunu bilmirik.



\## 4. amount > 1000 outlier-lərini silmək

\- Qərar: 119 sətir silindi.

\- Rədd edilən alternativ: saxlamaq.

\- Səbəb: median \~33 olduğu halda bunlar qeyri-realdır və cəmi gəliri təhrif edir.



\## 5. 2027 tarixli sifarişləri silmək

\- Qərar: 107 sətir silindi.

\- Rədd edilən alternativ: tarixi boş qoyub saxlamaq.

\- Səbəb: düzgün tarixi bilmirik, boş tarixli sətir şəhər x ay pivotuna düşməzdi.



\## 6. Müştərisi tapılmayan sifarişləri saxlamaq

\- Qərar: 793 sifariş saxlandı, city = "Naməlum".

\- Rədd edilən alternativ: silmək.

\- Səbəb: bunlar real satışlardır, problem müştəri cədvəlinin natamamlığındadır.



\## 7. Analizdə yalnız completed sifarişlər

\- Qərar: pivot və 1-ci/2-ci sifariş arası medianı yalnız completed sifarişlərlə hesablandı.

\- Rədd edilən alternativ: bütün statuslar.

\- Səbəb: cancelled və new gəlir deyil; iki hesablama ardıcıl olsun.

