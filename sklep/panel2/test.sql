\set ON_ERROR_STOP 1
\pset format unaligned
\pset tuples_only on
set role anon; select po_licz('wejscie','TikTok'), po_licz('wejscie','TikTok'), po_licz('kup','x'), po_licz('zly','TikTok');
select 'oferta', po_oferta(12,' Jan@Example.com ','bo tak'), po_oferta(12,'jan@example.com','znowu'), po_oferta(0,'a@b.pl',''), po_oferta(9,'zly mail',''), po_oferta(9,'ola@example.com','');
\set ON_ERROR_STOP 0
\echo -- niżej cztery odmowy
select * from po_oferty; select po_panel(7);
reset role; set role authenticated; select set_config('test.uid','22222222-2222-2222-2222-222222222222',false);
select po_panel(7); select po_odpowiedz(1,true);
\echo -- właściciel
\set ON_ERROR_STOP 1
select set_config('test.uid','11111111-1111-1111-1111-111111111111',false);
select po_panel(2); select po_odpowiedz(1,true); select po_odpowiedz(1,true); select po_wyslane(1); select po_odpowiedz(2,false);
\set ON_ERROR_STOP 0
\echo -- brak kodu na 9 zł:
select po_odpowiedz(2,true);
select po_panel(1)->'oferty';
