#!/usr/bin/env python3
# -- coding: utf-8 --
"""
Sistema Interactivo de Recomendaciones para Médicos e IPS
Ejecutar desde consola: python medical_recommendations.py
"""

import json
from datetime import datetime
import os
import random
from colorama import init, Fore, Style

init(autoreset=True)

class MedicalRecommendationSystem:
    def __init__(self):
        self.reblozyl_categories = ["Willing and Doing", "Willing with Constraints", "Less Willing & Constrained"]
        self.acceso_options = ["Efectivo", "Moderado", "Limitado"]
        self.comunicacion_options = ["Avanzada", "Intermedia", "Básica"]
        self.entorno_options = ["Favorable", "Moderado", "Restrictivo"]
        self.potencial_options = ["Alto", "Medio", "Bajo"]
        self.influencia_options = ["Alto impacto", "Impacto moderado", "Bajo impacto"]
        self.prioridad_options = ["ALTA", "MEDIA", "BAJA"]
        self.capacidad_options = ["Alta", "Media", "Baja"]
        self.volumen_options = ["Alto", "Medio", "Bajo"]
        self.adopcion_options = ["Alta", "Media", "Baja"]
        self.efectividad_acceso_options = ["Efectiva", "Moderada", "Limitada"]
        self.disc_types = ["D", "I", "S", "C"]
        self.canal_options = ["Email", "Presencial", "Teléfono", "WhatsApp", "Webinar", "Otros"]
        self.secciones = ["Atención", "Adopción", "Engagement", "Movilización"]
        self.hooks = [
            "Este puede ser el comienzo de una gran alianza.",
            "No se trata solo de medicamentos, se trata de transformar vidas.",
            "La clave está en la conexión, no solo en la prescripción."
        ]
        self.knowledge_base = self._build_knowledge_base()

    def _build_knowledge_base(self):
        return {
            "disc_profiles": {
                "D": {"descripcion": "Dominante", "comunicacion": "Sea directo", "estrategia": "Presente beneficios claros"},
                "I": {"descripcion": "Influyente", "comunicacion": "Sea entusiasta", "estrategia": "Use reconocimiento"},
                "S": {"descripcion": "Estable", "comunicacion": "Sea paciente", "estrategia": "Ofrezca soporte constante"},
                "C": {"descripcion": "Consciente", "comunicacion": "Proporcione datos", "estrategia": "Use evidencia"}
            },
            "canal_strategies": {
                "Email": "Envíe info detallada", "Presencial": "Programe visitas",
                "Teléfono": "Llamadas breves", "WhatsApp": "Mensajes concisos",
                "Webinar": "Sesiones educativas", "Otros": "Adapte el enfoque"
            }
        }

    def show_options(self, options, title):
        print(f"\n{Fore.CYAN + Style.BRIGHT}{title}:")
        for i, option in enumerate(options, 1):
            print(f"  {Fore.YELLOW}{i}. {option}")

    def get_user_choice(self, options, prompt):
        while True:
            try:
                choice = input(f"{Fore.GREEN}{prompt} (1-{len(options)}): {Style.RESET_ALL}").strip()
                if choice.isdigit():
                    idx = int(choice) - 1
                    if 0 <= idx < len(options):
                        return options[idx]
                print(f"{Fore.RED}❌ Por favor, seleccione una opción válida.{Style.RESET_ALL}")
            except KeyboardInterrupt:
                print("\nSaliendo...")
                exit()

    def evaluate_compatibility(self, tas_disc, medico_disc):
        compatible = {
            ("D", "I"), ("I", "D"), ("S", "C"), ("C", "S"),
            ("D", "D"), ("I", "I"), ("S", "S"), ("C", "C")
        }
        if (tas_disc, medico_disc) in compatible:
            return "🟢 Alta compatibilidad", "Enfoque natural y directo."
        elif tas_disc == medico_disc:
            return "🟢 Alta compatibilidad", "Estilo alineado. Aprovechar fortalezas comunes."
        elif tas_disc[0] in "DI" and medico_disc[0] in "SC" or tas_disc[0] in "SC" and medico_disc[0] in "DI":
            return "🔴 Baja compatibilidad", "Adaptar completamente estilo y enfoque."
        else:
            return "🟡 Compatibilidad media", "Ajustar estilo según respuesta del médico."

    def input_medico_data(self):
        print(f"\n{Fore.MAGENTA + Style.BRIGHT}=== INGRESO DE DATOS DEL MÉDICO ===")
        medico = {}
        medico["Target_Name"] = input(f"{Fore.CYAN}👨‍⚕ Nombre del médico: {Style.RESET_ALL}")

        self.show_options(self.secciones, "Sección de Campaña")
        medico["Seccion_Campana"] = self.get_user_choice(self.secciones, "Seleccione sección")

        self.show_options(self.reblozyl_categories, "Categoría REBLOZYL")
        medico["REBLOZYL_CATEGORY"] = self.get_user_choice(self.reblozyl_categories, "Seleccione categoría")

        self.show_options(self.acceso_options, "Acceso")
        medico["Acceso"] = self.get_user_choice(self.acceso_options, "Nivel de acceso")

        self.show_options(self.comunicacion_options, "Comunicación")
        medico["Comunicacion"] = self.get_user_choice(self.comunicacion_options, "Nivel de comunicación")

        self.show_options(self.entorno_options, "Entorno")
        medico["Entorno"] = self.get_user_choice(self.entorno_options, "Tipo de entorno")

        self.show_options(self.potencial_options, "Potencial")
        medico["Potencial"] = self.get_user_choice(self.potencial_options, "Nivel de potencial")

        self.show_options(self.influencia_options, "Influencia")
        medico["Influencia_ajustada"] = self.get_user_choice(self.influencia_options, "Nivel de influencia")

        self.show_options(self.prioridad_options, "Prioridad")
        medico["Prioridad_Final"] = self.get_user_choice(self.prioridad_options, "Nivel de prioridad")

        self.show_options(self.disc_types, "Perfil DISC del TAS")
        tas_disc = self.get_user_choice(self.disc_types, "Tipo DISC TAS")

        self.show_options(self.disc_types, "Perfil DISC del Médico")
        medico_disc = self.get_user_choice(self.disc_types, "Tipo DISC Médico")

        medico["TAS_DISC"] = tas_disc
        medico["Medico_DISC"] = medico_disc

        compat, estrategia = self.evaluate_compatibility(tas_disc, medico_disc)
        medico["Compatibilidad"] = compat
        medico["Recomendacion_Compatibilidad"] = estrategia

        self.show_options(self.canal_options, "Canal preferido")
        medico["Canal_Preferido"] = self.get_user_choice(self.canal_options, "Canal preferido")

        return medico

    def generate_recommendations(self, medico):
        rec = {
            "medico": medico["Target_Name"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "seccion": medico["Seccion_Campana"],
            "compatibilidad": medico["Compatibilidad"],
            "recomendaciones": []
        }

        rec["recomendaciones"].append({
            "categoria": f"📌 Sección de Campaña: {medico['Seccion_Campana']}",
            "mensaje": f"Adaptar enfoque según etapa: {medico['Seccion_Campana']}"
        })

        rec["recomendaciones"].append({
            "categoria": "🤝 Compatibilidad DISC",
            "mensaje": f"{medico['Compatibilidad']} - {medico['Recomendacion_Compatibilidad']}"
        })

        canal = medico["Canal_Preferido"]
        canal_msg = self.knowledge_base["canal_strategies"][canal]
        rec["recomendaciones"].append({
            "categoria": f"📡 Canal: {canal}",
            "mensaje": canal_msg
        })

        rec["hook"] = random.choice(self.hooks)

        return rec

    def display_recommendations(self, rec):
        print(f"\n{Fore.LIGHTBLUE_EX + Style.BRIGHT}════════════════════════════════════════════════════════════════")
        print(f"🎯 RECOMENDACIONES ESTRATÉGICAS PARA: {rec['medico'].upper()}")
        print("════════════════════════════════════════════════════════════════")
        print(f"📅 Fecha: {rec['timestamp']}")
        print(f"📌 Sección: {rec['seccion']} | 🤝 Compatibilidad: {rec['compatibilidad']}")
        print(f"────────────────────────────────────────────────────────────────")
        for r in rec["recomendaciones"]:
            print(f"\n{Fore.YELLOW + Style.BRIGHT}{r['categoria']}")
            print(f"{Fore.GREEN}→ {r['mensaje']}")
        print(f"\n{Fore.MAGENTA}★ HOOK ESPECIAL: {Fore.CYAN}{rec['hook']}\n")

    def main_menu(self):
        while True:
            print(f"\n{Fore.LIGHTCYAN_EX}══════════════════════════════════════════════════════════════")
            print(f"🏥  SISTEMA INTERACTIVO DE RECOMENDACIONES MÉDICAS  📋")
            print(f"══════════════════════════════════════════════════════════════")
            print(f"1️⃣  Ingresar datos del Médico")
            print(f"2️⃣  Salir")
            print(f"──────────────────────────────────────────────────────────────")
            opt = input(f"{Fore.GREEN}Seleccione una opción: {Style.RESET_ALL}")
            if opt == "1":
                medico = self.input_medico_data()
                rec = self.generate_recommendations(medico)
                self.display_recommendations(rec)
            elif opt == "2":
                print(f"{Fore.LIGHTGREEN_EX}👋 ¡Gracias por usar el sistema!")
                break
            else:
                print(f"{Fore.RED}❌ Opción inválida")

if __name__ == "__main__":
    MedicalRecommendationSystem().main_menu()
