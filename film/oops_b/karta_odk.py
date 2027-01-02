"""Karta bohatera do porównania: python karta_odk.py obrót plik"""
import sys; from odkrywca import *
czysto(); ustawienia(480, 720, 14); s = bpy.context.scene; s.render.threads_mode = 'FIXED'; s.render.threads = 4; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = hexk('#dfe9ff'); w.node_tree.nodes['Background'].inputs[1].default_value = .6
lampa('SUN', (-4, -7, 7), 3.6, '#ffe6c4', .05, (0, 0, 2)); lampa('AREA', (5, 3, 6), 420, '#ffd08a', 3., (0, 0, 3)); lampa('AREA', (3, -8, 2), 120, '#cfe0ff', 4., (0, 0, 2.5)); s.view_settings.look = 'AgX - High Contrast'; s.view_settings.exposure = -.25
L = odkrywca((0, 0, 0), float(sys.argv[1])); [L.reka(q, (q * 1.05, 0, 1.)) for q in (-1, 1)]; kamera((0, -15, 2.2), (0, 0, 1.85), 125, False); zrob(sys.argv[2])
