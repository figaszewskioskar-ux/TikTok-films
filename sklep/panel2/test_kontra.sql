\pset format unaligned
\pset tuples_only on
\set z '\'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa\''
set role anon;
select po_oferta(8,'jan@example.com','bo tak',:z), po_oferta(7,'ola@example.com',''), po_moja(:z);
\echo -- odmowy dla obcych
select po_kontra(1,12,''); select po_kontry(); select * from po_kody_stale;
reset role; set role authenticated; select set_config('test.uid','22222222-2222-2222-2222-222222222222',false); select po_kontra(1,12,'');
\echo -- wlasciciel: za malo, brak kodu, dobrze, drugi raz, sprzeczna odpowiedz
select set_config('test.uid','11111111-1111-1111-1111-111111111111',false);
select po_kontra(1,8,''); select po_kontra(1,13,''); select po_kontra(1,null,''); select po_kontra(1,12,' Trzymamy kciuki! '); select po_kontra(1,20,''); select po_odpowiedz(1,true); select po_odpowiedz(1,false);
\echo -- po odmowie tez mozna
select po_odpowiedz(2,false); select po_kontra(2,25,''); select po_wyslane(2); select po_kontry();
reset role; set role anon;
\echo -- klient widzi swoja, obcy znak nic
select po_moja(:z); select po_moja('bbbbbbbb-aaaa-4aaa-8aaa-aaaaaaaaaaaa');
