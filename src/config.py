"""All the project's settings and thresholds in one place.

If a number can be argued with ("why 31 and not 30?"), it lives here,
so there is exactly one copy to find and change.
"""

from pathlib import Path

from . import sources

# The Barcelona snapshot notebooks 01-02 analyse in depth. Inside Airbnb
# publishes a new one every quarter, so without this date the numbers
# cannot be reproduced. All snapshots are listed in src/sources.py.
SNAPSHOT_DATE = "2026-09-17"

# ---- paths -----------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
LISTINGS_FILE = sources.listings_path("barcelona", SNAPSHOT_DATE)
CLEAN_FILE = PROJECT_ROOT / "data" / "listings_clean.csv"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# ---- cleaning thresholds ---------------------------------------------
# Same cap as the Berlin project, kept for comparability. In Barcelona it
# removes 295 listings (2.7% of priced ones), almost all tourist entire
# homes; the 99th percentile is ~2,000 EUR.
MAX_PRICE = 1000

# The Catalan tourist-stay limit: a tourist flat (HUT) is let for an "estada
# de temporada", "a continuous period of 31 days or fewer" (Decret 75/2020,
# art. 221-1, as quoted in STC 64/2025, BOE-A-2025-7430). An HUT must be let
# whole (Llei 13/2002, art. 50 bis), so private rooms cannot hold one.
# Whether a 31-NIGHT booking counts as "31 days or fewer" is ambiguous, so
# listings are only ever labelled by what they ask: under 31, exactly 31 or
# over 31 nights minimum. A minimum stay is a setting, not a contract, an
# actual stay or a legal finding. During the snapshots this number had no
# legal meaning outside Catalonia, so 31+ is used there only as a common
# measurement threshold. Since 8 Oct 2026 (after the last snapshot) a national
# rule requires temporary leases to run more than 31 days (LAU art. 9 bis,
# added by RDL 29/2026).
STAY_LINE_NIGHTS = 31

# A host with this many listings or more is treated as professional.
PROFESSIONAL_MIN = 5

# ---- geography --------------------------------------------------------
# Barcelona's 10 districts, copied EXACTLY as they appear in the file.
# Check against df["neighbourhood_group"].unique() after download.
CENTRAL_DISTRICTS = [
    "Ciutat Vella",
    "Eixample",
    "Gràcia",
]

# ---- policy levers ----------------------------------------------------
# Selected rules, not every rule in force. Neutral by design: what the rule
# says, who it applies to and when, never who proposed it. Each record names
# its jurisdiction and mechanism, because the same-sounding rule differs
# between Catalonia and the rest of Spain. Texts were checked against the
# official gazettes on LEVERS_AS_OF; "sources" are primary texts.
LEVERS_AS_OF = "2026-12-16"
OBSERVATION_WINDOW = ("2025-12-14", "2026-09-28")  # first and last snapshot dates

POLICY_LEVERS = {
    "tourist_licence_phase_out": {
        "title": "Tourist-flat licence phase-out",
        "timeline_label": "Licence phase-out",
        "jurisdiction": "Catalonia (municipalities with housing-access problems, Barcelona included)",
        "applies_to": ["barcelona"],
        "mechanism": "Licensing transition",
        "rule": (
            "Existing tourist flats (HUT) in the affected municipalities must "
            "obtain an urban-planning licence within 5 years of the decree, or "
            "stop operating."
        ),
        "exceptions": [
            "Owners can request one extension of up to 5 more years, after "
            "year 4 and before the period ends (second transitional provision, para. 2).",
        ],
        "law": "Decret llei 3/2023, de 7 de novembre (DOGC 9036, 8 Nov 2023)",
        "applies_from": "2023-11-09",
        "deadline": "2028-11-09",
        "status": (
            "In force. Ratified by the Catalan Parliament on 20 Dec 2023; the "
            "constitutional challenge was dismissed in full (STC 64/2025, "
            "13 Mar 2025)."
        ),
        "status_checked_on": LEVERS_AS_OF,
        "sources": [
            {
                "label": "STC 64/2025 (BOE)",
                "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-7430",
            },
            {
                "label": "Ajuntament de Barcelona: holiday lets",
                "url": "https://ajuntament.barcelona.cat/urbanisme-accio-climatica-mobilitat-pla-barris-serveis-urbans/en/holiday-lets",
            },
        ],
        "notes": (
            "The 9 Nov 2028 date ends the regional transition. Barcelona City "
            "Council states on its website that it has decided to withdraw all "
            "tourist-flat licences in the city by 2028 (undated page, read 16 Dec "
            "2026). That is a stated policy, not a legal text, and extensions "
            "can still be requested."
        ),
        "data_limits": (
            "Which flats will obtain a licence or an extension, and what the "
            "others become after 2028: long-term homes, seasonal lets, sales "
            "or listings on other platforms. A stable register before a "
            "deadline says nothing about whether the policy will work, and a "
            "cancelled tourist use does not show conversion to a residential "
            "lease."
        ),
    },
    "rent_cap": {
        "title": "Rent limit in stressed zones",
        "timeline_label": "Rent limit",
        "jurisdiction": "Spain; applied in the Catalan zones declared by the Generalitat",
        "applies_to": ["barcelona"],
        "mechanism": "Rent limit on new leases",
        "rule": (
            "In a declared stressed zone, a new housing lease cannot exceed "
            "the last rent of the previous five years (after its annual "
            "update). For large landlords the reference-index maximum also "
            "applies, so the rent must respect both limits (LAU art. 17.6 "
            "and 17.7)."
        ),
        "exceptions": [
            "Up to +10% over the previous rent in the cases the law lists: "
            "rehabilitation, energy-saving or accessibility works finished in "
            "the previous two years, or a lease of 10 years or more.",
            "A flat with no lease in the last five years is limited by the "
            "index only where the ministry's resolution for that zone says so.",
        ],
        "law": "Ley 12/2023, de 24 de mayo; LAU art. 17.6-7; Resolució TER/800/2024 (Catalan zones)",
        "applies_from": "2024-03-16",
        "deadline": None,
        "status": (
            "In force. The zone was valid for 3 years from 16 Mar 2024. "
            "Resolució TER/3739/2026 (DOGC 19 Oct 2026) extends it for one more "
            "year in 118 municipalities, Barcelona included; the ministry "
            "published the extension in the BOE on 9 Dec 2026."
        ),
        "status_checked_on": LEVERS_AS_OF,
        "sources": [
            {
                "label": "LAU art. 17 (BOE, consolidated)",
                "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1994-26003#a17",
            },
            {
                "label": "Zone declaration summary (BOE-A-2024-5214)",
                "url": "https://www.boe.es/boe/dias/2024/03/15/pdfs/BOE-A-2024-5214.pdf",
            },
            {
                "label": "Zone extension (BOE-A-2026-25915)",
                "url": "https://www.boe.es/buscar/doc.php?id=BOE-A-2026-25915",
            },
        ],
        "notes": (
            "Since 8 Oct 2026 (after the last snapshot), RDL 29/2026 has "
            "also limited the rents of successive temporary leases and of "
            "room-by-room lets (LAU art. 17.8 and 17.9)."
        ),
        "data_limits": (
            "Whether the limit caused any change. The average rent moves with "
            "the mix of flats rented, and interest rates, wages and supply "
            "move rents at the same time. Compliance of individual contracts "
            "is not visible either."
        ),
    },
    "seasonal_rentals": {
        "title": "Rent limit extended to seasonal lets",
        "timeline_label": "Seasonal-let limit",
        "jurisdiction": "Catalonia",
        "applies_to": ["barcelona"],
        "mechanism": "Lease classification",
        "rule": (
            "In a stressed zone, a seasonal let that is not for exclusively "
            "holiday or leisure use is treated as a housing lease, so the "
            "same rent limits apply. The rents of simultaneous room contracts "
            "cannot exceed the maximum for the whole flat."
        ),
        "exceptions": [
            "Lets for exclusively recreational, tourist or holiday use are "
            "outside the rule (new art. 66 bis of Llei 18/2007).",
        ],
        "law": "Llei 11/2025, de 29 de desembre (DOGC 9574, 31 Dec 2025)",
        "applies_from": "2026-01-01",
        "deadline": None,
        "status": (
            "In force. A constitutional challenge was admitted for processing "
            "on 9 Jun 2026 (recurso 2415-2026, against arts. 2.2, 3.8, 5.5, "
            "5.6, 5.8, 5.9, 5.14, 5.15 and 8.1). No ruling was found as of "
            "the check date; the sources checked do not mention a suspension."
        ),
        "status_checked_on": LEVERS_AS_OF,
        "sources": [
            {
                "label": "Llei 11/2025 (BOE)",
                "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-5547",
            },
            {
                "label": "Challenge admitted (BOE-A-2026-13028)",
                "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-13028",
            },
        ],
        "notes": "",
        "data_limits": (
            "Whether seasonal lets respect the limit (that needs each flat's "
            "size and the official index), how long guests actually stay, and "
            "whether the winter dip after January is the law or an ordinary "
            "seasonal pattern."
        ),
    },
    "owners_vote_catalonia": {
        "title": "Owners' vote on tourist use: Catalonia",
        "timeline_label": "Owners' vote (Catalonia)",
        "jurisdiction": "Catalonia (its own Civil Code regime for horizontal property)",
        "applies_to": ["barcelona"],
        "mechanism": "Owners' vote on community statutes",
        "rule": (
            "Restricting tourist use through a community's statutes means "
            "changing the statutes, which needs the votes of 4/5 of the "
            "owners who also hold 4/5 of the participation shares "
            "(Catalan Civil Code art. 553-26.2.a)."
        ),
        "exceptions": [
            "The article applies unless a legal provision says otherwise; "
            "any Catalan tourism-specific provision was not exhaustively "
            "searched.",
        ],
        "law": "Llei 5/2006, llibre cinquè del Codi civil de Catalunya, art. 553-26",
        "applies_from": "2006-07-01",
        "deadline": None,
        "status": "In force (book five in force since 1 Jul 2006; article checked as consolidated).",
        "status_checked_on": LEVERS_AS_OF,
        "sources": [
            {
                "label": "Catalan Civil Code, book five (BOE, consolidated)",
                "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2006-11130#a55326",
            }
        ],
        "notes": (
            "That the national three-fifths rule does not apply in Catalonia, "
            "and that a ban only reaches new tourist licences, is reported by "
            "Catalan press (3Cat, VilaWeb, Betevé) and a Generalitat legal "
            "analysis; the statute text itself gives the 4/5 majority."
        ),
        "data_limits": (
            "Anything at building level. The files have no data on owners' "
            "associations or their votes."
        ),
    },
    "owners_approval_spain": {
        "title": "Owners' approval of tourist lets: rest of Spain",
        "timeline_label": "Owners' approval (ES)",
        "jurisdiction": "Spain, Ley de Propiedad Horizontal (applies to Madrid, Valencia, Málaga and Sevilla)",
        "applies_to": ["madrid", "valencia", "malaga", "sevilla"],
        "mechanism": "Prior community approval",
        "rule": (
            "A new tourist let needs the community's prior express approval. "
            "Approving, limiting, conditioning or prohibiting tourist lets "
            "takes 3/5 of the owners who also hold 3/5 of the shares "
            "(LPH arts. 7.3 and 17.12, as amended by LO 1/2025)."
        ),
        "exceptions": [
            "Lets already operating before 3 Apr 2025 under the tourist "
            "rules can continue (additional provision 2).",
        ],
        "law": "Ley Orgánica 1/2025, de 2 de enero (BOE 3 Jan 2025), amending the LPH",
        "applies_from": "2025-04-03",
        "deadline": None,
        "status": "In force.",
        "status_checked_on": LEVERS_AS_OF,
        "sources": [
            {
                "label": "Ley de Propiedad Horizontal (BOE, consolidated)",
                "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1960-10906",
            }
        ],
        "notes": "",
        "data_limits": (
            "Anything at building level. The files have no data on owners' "
            "associations or their votes."
        ),
    },
}

# Developments after the last snapshot: context for the reader, never an
# explanation of anything in the data.
POST_OBSERVATION_DEVELOPMENTS = [
    {
        "date": "2026-10-08",  # in force; published 7 Oct
        "title": "Real Decreto-ley 29/2026: national housing decree",
        "summary": (
            "Amends the national tenancy law (LAU) on temporary and room "
            "rentals: a temporary lease needs a real, provable reason for the "
            "tenant to live away from their habitual home and must run more "
            "than 31 days and, as a rule, no more than 12 months; in stressed "
            "zones the rent limits of LAU art. 17 apply to it. Until 31 Dec "
            "2027, rents above the reference-index maximum cannot rise, and "
            "other updates follow what the parties agree, at most 2% if they "
            "do not agree. Rental ads must show the unit's identification "
            "code where there is one. It also lets councils add a property-tax "
            "(IBI) surcharge on homes for tourist use, and applies the reduced "
            "10% VAT to furnished lets of up to 30 nights."
        ),
        "note": (
            "In force from 8 Oct 2026, after every snapshot used here, so it "
            "cannot explain any change in the data. With the Cortes dissolved, "
            "the Diputación Permanente validated it on 12 Nov 2026 "
            "(BOE-A-2026-23755, 13 Nov 2026). On 22 Oct 2026 the consumer "
            "affairs ministry asked two platforms to remove 8,318 listings, "
            "6,523 of them in the city of Madrid, that were advertised as "
            "seasonal but could be booked for fewer than 31 days. Summary read "
            "from the BOE text (BOE-A-2026-20823, 7 Oct 2026)."
        ),
        "url": "https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20823",
        "label": "Real Decreto-ley 29/2026",
        "short_label": "RDL 29/2026",
        "law": "Real Decreto-ley 29/2026, de 6 de octubre (BOE 7 Oct 2026) · Spain",
    }
]

# The Supreme Court annulled the state register of short-term lets created by
# RD 1312/2024 (the "national registration number" in Airbnb's licence field),
# keeping the digital one-stop window and the platforms' data duties.
NATIONAL_REGISTER_RULING = {
    "date": "2026-05-21",
    "ruling": "STS 620/2026",
    "url": (
        "https://www.poderjudicial.es/cgpj/es/Poder-Judicial/Tribunal-Supremo/Noticias-Judiciales/"
        "El-Tribunal-Supremo-anula-el-Registro-Unico-de-arrendamientos-de-corta-duracion-por-"
        "considerar-que-el-Estado-carece-de-competencia-para-su-creacion"
    ),
}

# Dated events that frame the snapshot. Context only, not analysed.
CONTEXT_EVENTS = {
    "general_election": "2026-11-29",
    "municipal_election": "2027-05-23",
}

# ---- translations -------------------------------------------------------
# Spanish and Catalan versions of the reader-facing lever texts. Law names
# stay in their official language. Same facts, same dates as the English
# records above; review by a native speaker before relying on the legal lines.
LEVER_I18N = {
    "tourist_licence_phase_out": {
        "es": {
            "title": "Fin progresivo de las licencias de vivienda de uso turístico",
            "timeline_label": "Fin de licencias",
            "jurisdiction": "Cataluña (municipios con problemas de acceso a la vivienda, incluida Barcelona)",
            "rule": (
                "Las viviendas de uso turístico (HUT) existentes en los municipios afectados deben "
                "obtener una licencia urbanística en un plazo de 5 años desde el decreto o dejar de funcionar."
            ),
            "exceptions": [
                "Los propietarios pueden pedir una única prórroga de hasta 5 años más, después del cuarto "
                "año y antes de que acabe el plazo (disposición transitoria segunda, apartado 2).",
            ],
            "status": (
                "Vigente. Convalidado por el Parlament de Catalunya el 20 dic. 2023; el recurso de "
                "inconstitucionalidad se desestimó por completo (STC 64/2025, 13 mar. 2025)."
            ),
            "notes": (
                "El 9 de noviembre de 2028 termina la transición autonómica. El Ayuntamiento de Barcelona "
                "dice en su web que ha decidido retirar todas las licencias de vivienda turística de la ciudad "
                "antes de 2028 (página sin fecha, consultada el 16 de diciembre de 2026). Es una política "
                "anunciada, no un texto legal, y se pueden seguir pidiendo prórrogas."
            ),
            "data_limits": (
                "Qué viviendas obtendrán una licencia o una prórroga, y en qué se convertirán las demás "
                "después de 2028: viviendas habituales, alquileres de temporada, ventas o anuncios en otras "
                "plataformas. Un registro estable antes de una fecha límite no dice nada sobre si la política "
                "funcionará, y la baja de un uso turístico no demuestra que el piso pase a alquiler residencial."
            ),
        },
        "ca": {
            "title": "Fi progressiu de les llicències d'habitatge d'ús turístic",
            "timeline_label": "Fi de llicències",
            "jurisdiction": "Catalunya (municipis amb problemes d'accés a l'habitatge, Barcelona inclosa)",
            "rule": (
                "Els habitatges d'ús turístic (HUT) existents als municipis afectats han d'obtenir una "
                "llicència urbanística en un termini de 5 anys des del decret o deixar de funcionar."
            ),
            "exceptions": [
                "Els propietaris poden demanar una única pròrroga de fins a 5 anys més, després del quart "
                "any i abans que acabi el termini (disposició transitòria segona, apartat 2).",
            ],
            "status": (
                "Vigent. Convalidat pel Parlament de Catalunya el 20 des. 2023; el recurs "
                "d'inconstitucionalitat es va desestimar íntegrament (STC 64/2025, 13 març 2025)."
            ),
            "notes": (
                "El 9 de novembre de 2028 acaba la transició autonòmica. L'Ajuntament de Barcelona diu al "
                "seu web que ha decidit retirar totes les llicències d'habitatge d'ús turístic de la ciutat "
                "abans del 2028 (pàgina sense data, consultada el 16 de desembre de 2026). És una política "
                "anunciada, no un text legal, i encara es poden demanar pròrrogues."
            ),
            "data_limits": (
                "Quins habitatges obtindran una llicència o una pròrroga, i què esdevindran els altres "
                "després del 2028: habitatges habituals, lloguers de temporada, vendes o anuncis en altres "
                "plataformes. Un registre estable abans d'una data límit no diu res sobre si la política "
                "funcionarà, i la baixa d'un ús turístic no demostra que el pis passi a lloguer residencial."
            ),
        },
    },
    "rent_cap": {
        "es": {
            "title": "Límite del alquiler en zonas tensionadas",
            "timeline_label": "Límite del alquiler",
            "jurisdiction": "España; aplicado en las zonas catalanas declaradas por la Generalitat",
            "rule": (
                "En una zona tensionada declarada, un nuevo contrato de alquiler de vivienda no puede "
                "superar la última renta de los cinco años anteriores (tras su actualización anual). A los "
                "grandes tenedores también se les aplica el máximo del índice de referencia, así que la renta "
                "debe respetar los dos límites (LAU art. 17.6 y 17.7)."
            ),
            "exceptions": [
                "Hasta un 10 % más sobre la renta anterior en los casos que fija la ley: obras de "
                "rehabilitación, ahorro energético o accesibilidad terminadas en los dos años anteriores, "
                "o un contrato de 10 años o más.",
                "Una vivienda sin contrato en los últimos cinco años solo queda limitada por el índice "
                "cuando así lo dice la resolución del ministerio para esa zona.",
            ],
            "status": (
                "Vigente. La zona era válida durante 3 años desde el 16 de marzo de 2024. La Resolució "
                "TER/3739/2026 (DOGC 19 oct. 2026) la prorroga un año más en 118 municipios, Barcelona "
                "incluida; el ministerio publicó la prórroga en el BOE el 9 de diciembre de 2026."
            ),
            "notes": (
                "Desde el 8 de octubre de 2026 (después de la última captura), el RDL 29/2026 también "
                "limita la renta de los contratos de temporada sucesivos y de los alquileres por "
                "habitaciones (LAU art. 17.8 y 17.9)."
            ),
            "data_limits": (
                "Si el límite causó algún cambio. La renta media se mueve con el tipo de pisos alquilados, "
                "y los tipos de interés, los salarios y la oferta mueven los alquileres al mismo tiempo. "
                "Tampoco se ve si cada contrato lo cumple."
            ),
        },
        "ca": {
            "title": "Límit del lloguer a les àrees de mercat residencial tens",
            "timeline_label": "Límit del lloguer",
            "jurisdiction": "Espanya; aplicat a les àrees catalanes declarades per la Generalitat",
            "rule": (
                "En una àrea de mercat residencial tens declarada, un nou contracte de lloguer d'habitatge "
                "no pot superar l'última renda dels cinc anys anteriors (després de l'actualització anual). "
                "Als grans tenidors també se'ls aplica el màxim de l'índex de referència, de manera que la "
                "renda ha de respectar tots dos límits (LAU art. 17.6 i 17.7)."
            ),
            "exceptions": [
                "Fins a un 10 % més sobre la renda anterior en els casos que fixa la llei: obres de "
                "rehabilitació, estalvi energètic o accessibilitat acabades en els dos anys anteriors, "
                "o un contracte de 10 anys o més.",
                "Un habitatge sense contracte els últims cinc anys només queda limitat per l'índex quan "
                "així ho diu la resolució del ministeri per a aquella àrea.",
            ],
            "status": (
                "Vigent. L'àrea era vàlida durant 3 anys des del 16 de març de 2024. La Resolució "
                "TER/3739/2026 (DOGC 19 oct. 2026) la prorroga un any més en 118 municipis, Barcelona "
                "inclosa; el ministeri va publicar la pròrroga al BOE el 9 de desembre de 2026."
            ),
            "notes": (
                "Des del 8 d'octubre de 2026 (després de l'última captura), el RDL 29/2026 també limita "
                "la renda dels contractes de temporada successius i dels lloguers per habitacions "
                "(LAU art. 17.8 i 17.9)."
            ),
            "data_limits": (
                "Si el límit va causar algun canvi. La renda mitjana es mou amb el tipus de pisos llogats, "
                "i els tipus d'interès, els salaris i l'oferta mouen els lloguers alhora. Tampoc no es veu "
                "si cada contracte el compleix."
            ),
        },
    },
    "seasonal_rentals": {
        "es": {
            "title": "Límite del alquiler extendido a los alquileres de temporada",
            "timeline_label": "Límite en alquiler de temporada",
            "jurisdiction": "Cataluña",
            "rule": (
                "En una zona tensionada, un alquiler de temporada que no sea para un uso exclusivamente "
                "vacacional o de ocio se trata como un alquiler de vivienda, así que se le aplican los mismos "
                "límites de renta. Las rentas de los contratos de habitaciones simultáneos no pueden superar "
                "el máximo de la vivienda entera."
            ),
            "exceptions": [
                "Los alquileres para un uso exclusivamente recreativo, turístico o vacacional quedan fuera "
                "de la norma (nuevo art. 66 bis de la Llei 18/2007).",
            ],
            "status": (
                "Vigente. El 9 jun. 2026 se admitió a trámite un recurso de inconstitucionalidad (recurso "
                "2415-2026, contra los arts. 2.2, 3.8, 5.5, 5.6, 5.8, 5.9, 5.14, 5.15 y 8.1). En la fecha de "
                "comprobación no constaba sentencia; las fuentes consultadas no mencionan ninguna suspensión."
            ),
            "notes": "",
            "data_limits": (
                "Si los alquileres de temporada respetan el límite (eso requiere la superficie de cada piso "
                "y el índice oficial), cuánto se quedan realmente los huéspedes, y si el descenso invernal "
                "después de enero se debe a la ley o a un patrón estacional normal."
            ),
        },
        "ca": {
            "title": "Límit del lloguer estès als lloguers de temporada",
            "timeline_label": "Límit al lloguer de temporada",
            "jurisdiction": "Catalunya",
            "rule": (
                "En una àrea tensa, un lloguer de temporada que no sigui per a un ús exclusivament "
                "vacacional o d'oci es tracta com un lloguer d'habitatge, de manera que s'hi apliquen els "
                "mateixos límits de renda. Les rendes dels contractes d'habitacions simultanis no poden "
                "superar el màxim de l'habitatge sencer."
            ),
            "exceptions": [
                "Els lloguers per a un ús exclusivament recreatiu, turístic o vacacional queden fora de la "
                "norma (nou art. 66 bis de la Llei 18/2007).",
            ],
            "status": (
                "Vigent. El 9 juny 2026 es va admetre a tràmit un recurs d'inconstitucionalitat (recurs "
                "2415-2026, contra els arts. 2.2, 3.8, 5.5, 5.6, 5.8, 5.9, 5.14, 5.15 i 8.1). En la data de "
                "comprovació no constava cap sentència; les fonts consultades no esmenten cap suspensió."
            ),
            "notes": "",
            "data_limits": (
                "Si els lloguers de temporada respecten el límit (cal la superfície de cada pis i l'índex "
                "oficial), quant es queden realment els hostes, i si la baixada hivernal després de gener es "
                "deu a la llei o a un patró estacional normal."
            ),
        },
    },
    "owners_vote_catalonia": {
        "es": {
            "title": "Voto de los propietarios sobre el uso turístico: Cataluña",
            "timeline_label": "Voto de propietarios (Cataluña)",
            "jurisdiction": "Cataluña (régimen propio de propiedad horizontal en su Código civil)",
            "rule": (
                "Restringir el uso turístico mediante los estatutos de la comunidad supone modificarlos, lo "
                "que exige el voto de 4/5 de los propietarios que representen también 4/5 de las cuotas de "
                "participación (Código civil de Cataluña, art. 553-26.2.a)."
            ),
            "exceptions": [
                "El artículo se aplica salvo que una disposición legal diga otra cosa; no se han buscado de "
                "forma exhaustiva normas catalanas específicas de turismo.",
            ],
            "status": "Vigente (libro quinto en vigor desde el 1 jul. 2006; artículo comprobado en su versión consolidada).",
            "notes": (
                "Que la regla estatal de tres quintos no se aplica en Cataluña, y que una prohibición solo "
                "alcanza a las nuevas licencias turísticas, lo recogen la prensa catalana (3Cat, VilaWeb, "
                "Betevé) y un análisis jurídico de la Generalitat; el propio texto legal da la mayoría de 4/5."
            ),
            "data_limits": "Nada a escala de edificio. Los archivos no tienen datos sobre comunidades de propietarios ni sus votaciones.",
        },
        "ca": {
            "title": "Vot dels propietaris sobre l'ús turístic: Catalunya",
            "timeline_label": "Vot de propietaris (Catalunya)",
            "jurisdiction": "Catalunya (règim propi de propietat horitzontal al seu Codi civil)",
            "rule": (
                "Restringir l'ús turístic mitjançant els estatuts de la comunitat vol dir modificar-los, cosa "
                "que exigeix el vot de 4/5 dels propietaris que representin també 4/5 de les quotes de "
                "participació (Codi civil de Catalunya, art. 553-26.2.a)."
            ),
            "exceptions": [
                "L'article s'aplica llevat que una disposició legal digui una altra cosa; no s'han cercat de "
                "manera exhaustiva normes catalanes específiques de turisme.",
            ],
            "status": "Vigent (llibre cinquè en vigor des de l'1 jul. 2006; article comprovat en la versió consolidada).",
            "notes": (
                "Que la regla estatal de tres cinquens no s'aplica a Catalunya, i que una prohibició només "
                "afecta les noves llicències turístiques, ho recullen la premsa catalana (3Cat, VilaWeb, "
                "Betevé) i una anàlisi jurídica de la Generalitat; el text legal mateix fixa la majoria de 4/5."
            ),
            "data_limits": "Res a escala d'edifici. Els fitxers no tenen dades sobre comunitats de propietaris ni les seves votacions.",
        },
    },
    "owners_approval_spain": {
        "es": {
            "title": "Aprobación de los propietarios para alquileres turísticos: resto de España",
            "timeline_label": "Aprobación de propietarios (ES)",
            "jurisdiction": "España, Ley de Propiedad Horizontal (se aplica en Madrid, Valencia, Málaga y Sevilla)",
            "rule": (
                "Un nuevo alquiler turístico necesita la aprobación previa y expresa de la comunidad. "
                "Aprobar, limitar, condicionar o prohibir los alquileres turísticos requiere 3/5 de los "
                "propietarios que representen también 3/5 de las cuotas (LPH arts. 7.3 y 17.12, en la "
                "redacción de la LO 1/2025)."
            ),
            "exceptions": [
                "Los alquileres que ya funcionaban antes del 3 abr. 2025 conforme a la normativa turística "
                "pueden continuar (disposición adicional segunda).",
            ],
            "status": "Vigente.",
            "notes": "",
            "data_limits": "Nada a escala de edificio. Los archivos no tienen datos sobre comunidades de propietarios ni sus votaciones.",
        },
        "ca": {
            "title": "Aprovació dels propietaris per als lloguers turístics: resta d'Espanya",
            "timeline_label": "Aprovació de propietaris (ES)",
            "jurisdiction": "Espanya, Ley de Propiedad Horizontal (s'aplica a Madrid, València, Màlaga i Sevilla)",
            "rule": (
                "Un nou lloguer turístic necessita l'aprovació prèvia i expressa de la comunitat. Aprovar, "
                "limitar, condicionar o prohibir els lloguers turístics requereix 3/5 dels propietaris que "
                "representin també 3/5 de les quotes (LPH arts. 7.3 i 17.12, en la redacció de la LO 1/2025)."
            ),
            "exceptions": [
                "Els lloguers que ja funcionaven abans del 3 abr. 2025 d'acord amb la normativa turística "
                "poden continuar (disposició addicional segona).",
            ],
            "status": "Vigent.",
            "notes": "",
            "data_limits": "Res a escala d'edifici. Els fitxers no tenen dades sobre comunitats de propietaris ni les seves votacions.",
        },
    },
}
for _key, _texts in LEVER_I18N.items():
    POLICY_LEVERS[_key]["i18n"] = _texts

LATER_I18N = {
    "2026-10-08": {
        "es": {
            "title": "Real Decreto-ley 29/2026: decreto estatal de vivienda",
            "summary": (
                "Modifica la Ley de Arrendamientos Urbanos (LAU) en los alquileres de temporada y por "
                "habitaciones: un contrato de temporada necesita una causa real y acreditable por la que el "
                "inquilino viva fuera de su vivienda habitual, y debe durar más de 31 días y, como regla "
                "general, no más de 12 meses; en zonas tensionadas se le aplican los límites de renta del "
                "art. 17 de la LAU. Hasta el 31 de diciembre de 2027, las rentas que superan el máximo del "
                "índice de referencia no pueden subir, y las demás actualizaciones siguen lo que pacten las "
                "partes, con un máximo del 2 % si no hay acuerdo. Los anuncios de alquiler deben mostrar el "
                "código identificativo de la vivienda cuando lo haya. También permite a los ayuntamientos "
                "aplicar un recargo en el IBI a las viviendas de uso turístico y aplica el IVA reducido del "
                "10 % a los alquileres amueblados de hasta 30 noches."
            ),
            "note": (
                "En vigor desde el 8 de octubre de 2026, después de todas las capturas usadas aquí, así que "
                "no puede explicar ningún cambio en los datos. Con las Cortes disueltas, la Diputación "
                "Permanente lo convalidó el 12 de noviembre de 2026 (BOE-A-2026-23755, 13 nov. 2026). El 22 "
                "de octubre de 2026, el Ministerio de Consumo pidió a dos plataformas retirar 8.318 anuncios, "
                "6.523 de ellos en la ciudad de Madrid, que se anunciaban como de temporada pero se podían "
                "reservar por menos de 31 días. Resumen leído del texto del BOE (BOE-A-2026-20823, 7 oct. 2026)."
            ),
        },
        "ca": {
            "title": "Real Decreto-ley 29/2026: decret estatal d'habitatge",
            "summary": (
                "Modifica la Ley de Arrendamientos Urbanos (LAU) en els lloguers de temporada i per "
                "habitacions: un contracte de temporada necessita una causa real i acreditable per la qual "
                "l'inquilí visqui fora del seu habitatge habitual, i ha de durar més de 31 dies i, com a regla "
                "general, no més de 12 mesos; a les àrees tenses s'hi apliquen els límits de renda de l'art. 17 "
                "de la LAU. Fins al 31 de desembre de 2027, les rendes que superen el màxim de l'índex de "
                "referència no poden pujar, i les altres actualitzacions segueixen el que pactin les parts, "
                "amb un màxim del 2 % si no hi ha acord. Els anuncis de lloguer han de mostrar el codi "
                "identificatiu de l'habitatge quan n'hi hagi. També permet als ajuntaments aplicar un recàrrec "
                "a l'IBI als habitatges d'ús turístic i aplica l'IVA reduït del 10 % als lloguers moblats de "
                "fins a 30 nits."
            ),
            "note": (
                "En vigor des del 8 d'octubre de 2026, després de totes les captures que s'usen aquí, de "
                "manera que no pot explicar cap canvi en les dades. Amb les Corts dissoltes, la Diputació "
                "Permanent el va convalidar el 12 de novembre de 2026 (BOE-A-2026-23755, 13 nov. 2026). El 22 "
                "d'octubre de 2026, el Ministeri de Consum va demanar a dues plataformes que retiressin 8.318 "
                "anuncis, 6.523 dels quals a la ciutat de Madrid, que s'anunciaven com de temporada però es "
                "podien reservar per menys de 31 dies. Resum llegit del text del BOE (BOE-A-2026-20823, 7 oct. 2026)."
            ),
        },
    },
}
for _later in POST_OBSERVATION_DEVELOPMENTS:
    if _later["date"] in LATER_I18N:
        _later["i18n"] = LATER_I18N[_later["date"]]

# ---- publication ---------------------------------------------------------
AUTHOR = "Renzo Rico"
PUBLISHED_ON = "2026-11-12"

SEED = 42
