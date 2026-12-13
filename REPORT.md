\# Hesabat (ID: 2026201202, qrup M656a)



\## 1. Sətir sayları

\- Sifarişlər: başlanğıc \*\*61555\*\*, son \*\*60509\*\* (cəmi 1046 sətir atıldı).

\- Müştərilər: başlanğıc \*\*2224\*\*, son \*\*2202\*\* (22 dublikat atıldı).



\## 2. Atılan sətir qrupları və səbəblər

| Qrup | Say | Səbəb |

|---|---|---|

| Tam dublikat sifariş | 353 | Unikallıq; eyni sifariş iki dəfə sayılmasın |

| 2027 tarixi | 107 | Data 2026-ya aiddir, gələcək tarix səhvdir |

| Boş amount (N/A) | 182 | Doldurmaq uydurma gəlir yaradardı |

| Mənfi amount | 285 | Məbləğ mənfi ola bilməz; refund, yoxsa səhv, bilinmir |

| amount > 1000 | 119 | Outlier, bax bölmə 3 |



Yoxlama: 353 + 107 + 182 + 285 + 119 = 1046; 61555 − 1046 = 60509.



Addımların sırası sayları dəyişir: boş amount ilkin sayımda 184 idi, amma 2 sətir artıq 2027 tarixi ilə silindiyi üçün 182 qaldı.



Silinməyən: müştərisi tapılmayan \*\*793\*\* sifariş saxlandı (city = "Naməlum"), çünki bunlar real satışlardır.



\## 3. Outlier əsası

Median \~33, 75%-lik kvantil 56.87, maksimum 150630. Məbləğlər təxminən lognormal paylanıb; 1000 həddi lognormal paylanmanın loqarifmik miqyasında medianından təxminən 4 standart sapma yuxarıdadır., yəni təbii dəyər kimi çox az ehtimallıdır. Bu sətirləri \*\*sildim\*\*, çünki bir neçə nəhəng dəyər cəmi gəliri təhrif edirdi. Məhdudiyyət: 1000 həddi özüm seçdiyim qərardır.



\## 4. Analitik nəticələr

\- Ən çox gəlirli şəhər × ay xanası: \*\*Sumqayıt, oktyabr, 31619.06\*\*.

\- Bütün şəhərlərin cəmi üzrə ən gəlirli ay: \*\*iyul\*\*; cəmi üzrə ən gəlirli şəhər: \*\*Sumqayıt\*\*.

\- Birinci və ikinci completed sifariş arasındakı günlərin medianı: \*\*18.0 gün\*\* (2232 müştəri üzrə).



\## 5. pandas və Polars

| | 1-ci | 2-ci | 3-cü | Orta |

|---|---|---|---|---|

| pandas | 0.086 | 0.084 | 0.084 | \*\*0.084 san\*\* |

| Polars (lazy) | 0.032 | 0.026 | 0.025 | \*\*0.028 san\*\* |



Polars təxminən \*\*3.06 dəfə\*\* sürətlidir. Hər iki pivot eynidir (`np.allclose` = True). Polars-da pivot lazy API-də olmadığı üçün `group\_by` lazy getdi, sonda `collect()` edib kiçik nəticəni pivot etdim. `explain()` çıxışı `polars\_explain.txt`-dədir.



\## 6. Maraqlı məsləhətlər

\- `df.sample(15, random\_state=1)` ilə faylın təsadüfi sətirlərinə baxdım. `head()` yalnız əvvəli göstərir, bu isə ortadakı problemləri də göstərir.

\- `lf.explain(optimized=True)` ilə gördüm ki, Polars `amount` filtrlərini CSV oxunarkən tətbiq edir, yəni lazımsız sətirləri yaddaşa yükləmir.

