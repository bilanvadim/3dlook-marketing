---
product: fitxpress
profile: katya
campaign: 2026-12-14-latam-glp1-programs
created: 2026-12-15
stage: validate
status: awaiting_review
---

# ICP Validation Summary — 2026-12-14-latam-glp1-programs

Pass 3 (2026-12-15), all 615 people. This pass did three things. It decided the 67 people from the second Apollo enrich by program titles. It applied Vadim's decisions after the checkpoint (column "Pass" = `3 (B)`). It ran a consistency pass on look-alike rows, one rule per class, with the rule named in each reason (`3 (C)`):

- **C1, site heads at large groups:** a single-clinic, single-hospital or site head FAILs unless that site hosts the group's obesity or metabolic center. In that case the head is PASS as `referral`.
- **C2, "medical director, unit not shown":** a real profile whose title, headline and current role show no hospital, center or region is WEAK. An empty or templated profile stays FAIL on identity.
- **C3, food-service nutrition:** a food-service, gastronomy or kitchen-quality profile FAILs. Clinical or program nutrition stays.
- **Cap:** 30 to send per company at large groups, counted across all three passes.

## Stats

- **All 615:** **PASS 159** (P1 14 · P2 59 · P3 86) · **WEAK 56** · **FAIL 400**. 2 of the FAILs are registry exclusions (Liti, already contacted from katya).
- Angles among all PASS: retention 55 · referral 54 · product 37 · technical-integration 13.
- **Pass 3, the 67 new people only:** **PASS 29** (P1 4 · P2 16 · P3 9) · **WEAK 9** · **FAIL 29** · angles: retention 19 · product 5 · referral 5.
- **Vadim's decisions (B): 24 lines changed.** 23 people flipped: 14 WEAK to PASS (the 11 strongest WEAK, and the Avena CEO, CTO and mobile lead) and 9 FAIL to PASS (6 health-plan network and physician-relations directors, the 2 Auna country heads, Paula Garavito). The 24th line is the Avena backend head, who stays WEAK with a new reason (the third engineering lead).
- **Consistency pass (C): 24 lines changed.** 11 people flipped: Lenin Mogollon PASS to FAIL (C1); Pedro Vieira PASS to WEAK (C2); Xenia Tirado, Erik Cortina, Clara Fontana, Yuri Barnabe, Alexis Cerda Bizama and Cristian Gonzalez Valdes FAIL to WEAK (C2); Juliana Gomes PASS to FAIL; Andrea Martinez and Maria Fernanda Mackenna WEAK to FAIL (C3). The other 13 lines are reason-only: the 4 Einstein main-hospital directors (C1), 7 existing C2 WEAKs, Cristiane Hanasihiro (C3) and the tense fix on Jorge Madrinan's reason that QC asked for.
- **Cap:** no company is near 30. Hapvida is highest at 23/30, then Amil and Auna at 13/30. Nobody was cut by the cap. `apply-decisions` printed the same counts by company. Its only mislabeled group is "Tijuana", which is Obesity Control Center.

| Company | People | To send | new in pass 3 | flipped in by Vadim (B) | lost in C | vs cap 30 | WEAK | FAIL |
|---|---|---|---|---|---|---|---|---|
| Hapvida NotreDame Intermedica | 88 | 23 | 3 | 7 | 0 | 23/30 | 4 | 61 |
| Amil | 35 | 13 | 3 | 5 | 0 | 13/30 | 1 | 21 |
| Auna / Clinica Delgado | 36 | 13 | 2 | 2 | 1 | 13/30 | 6 | 17 |
| Hospital Israelita Albert Einstein | 43 | 10 | 5 | 0 | 1 | 10/30 | 5 | 28 |
| Hospital Alemao Oswaldo Cruz | 34 | 9 | 2 | 0 | 1 | 9/30 | 3 | 22 |
| RedSalud | 35 | 9 | 2 | 2 | 0 | 9/30 | 6 | 20 |
| Clinica Alemana | 32 | 8 | 0 | 0 | 0 | 8/30 | 1 | 23 |
| Hospital Italiano de Buenos Aires | 24 | 8 | 3 | 0 | 0 | 8/30 | 3 | 13 |
| Keralty / Colsanitas | 72 | 8 | 0 | 1 | 0 | 8/30 | 6 | 58 |
| RD Saude | 40 | 8 | 0 | 0 | 0 | 8/30 | 2 | 30 |
| Clinica Santa Maria | 26 | 6 | 2 | 0 | 0 | 6/30 | 2 | 18 |
| Hospital Aleman | 23 | 5 | 0 | 0 | 0 | 5/30 | 1 | 17 |
| Rede D'Or Sao Luiz | 36 | 5 | 3 | 0 | 0 | 5/30 | 6 | 25 |
| Bradesco Saude | 16 | 4 | 1 | 0 | 0 | 4/30 | 3 | 9 |
| Clinica Anglo Americana | 8 | 4 | 1 | 0 | 0 | 4/30 | 0 | 4 |
| Fundacion Valle del Lili | 14 | 4 | 1 | 1 | 0 | 4/30 | 0 | 10 |
| Unimed Curitiba | 11 | 4 | 1 | 0 | 0 | 4/30 | 3 | 4 |
| Avena | 4 | 3 | 0 | 3 | 0 | 3/30 | 1 | 0 |
| Clinica del Occidente | 6 | 2 | 0 | 1 | 0 | 2/30 | 1 | 3 |
| Grupo Sabin (Sabin Clinic) | 12 | 2 | 0 | 0 | 0 | 2/30 | 0 | 10 |
| Hospital Vozandes | 4 | 2 | 0 | 0 | 0 | 2/30 | 0 | 2 |
| Obesity Health | 2 | 2 | 0 | 0 | 0 | 2/30 | 0 | 0 |
| Telemedicina Morsch | 2 | 2 | 0 | 1 | 0 | 2/30 | 0 | 0 |
| Althera | 2 | 1 | 0 | 0 | 0 | 1/30 | 0 | 1 |
| Mettabolic | 1 | 1 | 0 | 0 | 0 | 1/30 | 0 | 0 |
| NuClinic | 1 | 1 | 0 | 0 | 0 | 1/30 | 0 | 0 |
| Obesity Control Center | 2 | 1 | 0 | 0 | 0 | 1/30 | 0 | 1 |
| Unimed Guarulhos | 3 | 1 | 0 | 0 | 0 | 1/30 | 1 | 1 |
| Liti | 2 | 0 | 0 | 0 | 0 | 0/30 | 0 | 2 |
| Unimed Sobral | 1 | 0 | 0 | 0 | 0 | 0/30 | 1 | 0 |

Main FAIL reasons among the 29 new FAILs: hospital, unit or regional nutrition leads at large groups 9 (2 of them food-service, rule C3) · employee wellbeing and HR 8 · identity (empty or templated profile) 3 · obesity-program admin staff and a nursing student 3 · single-site, site-operations or specialty heads 3 · left or out of market 2 · postgraduate teaching 1.

## Proposed to SEND

All 159 are listed. Pass: 1 = Hlib's export, 2 = Apollo top-up, 3 = program-title enrich, 3 (B) = flipped by Vadim's decisions, 3 (C) = verdict or reason changed in the consistency pass.

| Группа | Человек | Title | P | Angle | Pass |
|---|---|---|---|---|---|
| Althera | Vander Valente | Founder & CEO | 2 | product | 1 |
| Amil | Ademir Martins | Diretor da rede verticalizada | 2 | retention | 1 |
| Amil | Andreia Medina | Coordenador Telemedicina Rede Total Care. | 2 | retention | 3 |
| Amil | Dr. Fernando Sanz Sogayar | diretoria de serviços próprios | 2 | retention | 3 (B) |
| Amil | Thatiane Calixto | Diretora de Produtos | 2 | product | 1 |
| Amil | Anderson Luis | CEO da Rede Totalcare -Amil | 3 | retention | 3 (B) |
| Amil | Carlos Furlan | IT Director | 3 | technical-integration | 1 |
| Amil | Francileuda Lima Caminha Dias | Diretora executiva de operações | 3 | retention | 3 (B) |
| Amil | Joice Beixiga | Coordenador de Enfermagem- Gestão de Saúde Corporativa | 3 | retention | 3 |
| Amil | Lucas Marchi | Gerente Executivo - Diretoria Estratégica - Negociações, Pronto Socor… | 3 | referral | 3 |
| Amil | Marcia Gisele Monteiro de Queiroz Jurado | Diretora de Gestão de Rede Nacional | 3 | referral | 3 (B) |
| Amil | Marco Antônio F Santos , MD , MBA. | Diretor Executivo | 3 | referral | 1 |
| Amil | Silmara Leite | Superintendente Relacionamento Cliente Corporate | 3 | referral | 1 |
| Amil | Tathyana Pinheiro | Diretora de Fidelização e Relacionamento médico | 3 | referral | 3 (B) |
| Auna / Clinica Delgado | Carmen Morales Arellano | Gerente Regional de Gestión de Salud Poblacional | 2 | retention | 3 |
| Auna / Clinica Delgado | Daniel Buendia | Chief Medical Officer | 2 | retention | 2 |
| Auna / Clinica Delgado | Mariaelena Angulo Mendieta | Product Manager | 2 | product | 2 |
| Auna / Clinica Delgado | Myriam Uribe G | Gerente Centros de Bienestar / Centros Preventivos AUNA | 2 | retention | 3 |
| Auna / Clinica Delgado | Rosanna Moreno Paretto | Gerente de Producto Digital | 2 | product | 2 |
| Auna / Clinica Delgado | Carlos Aguilar Ojeda | Director General Auna México | 3 | referral | 3 (B) |
| Auna / Clinica Delgado | Carolina Nishimura | IT Product Manager | 3 | product | 2 |
| Auna / Clinica Delgado | Gisele Remy | CFO / Executive Vice President of Finance | 3 | referral | 2 |
| Auna / Clinica Delgado | Grecia Alcalde Olivo | Product Manager | 3 | product | 2 |
| Auna / Clinica Delgado | Milagros Castanos Perez | Product Manager | 3 | product | 2 |
| Auna / Clinica Delgado | Pablo Cervera | Gerente General - Red Colombia | 3 | referral | 3 (B) |
| Auna / Clinica Delgado | Paola Lengua | Product Manager | 3 | product | 2 |
| Auna / Clinica Delgado | Rayet Harb | Chief Operations Officer Latam / Operations Executive VicePresident L… | 3 | referral | 2 |
| Avena | Javier Alvarez | CEO | 2 | product | 3 (B) |
| Avena | Oscar Sandoval Arellano | Head of Mobile Development | 3 | technical-integration | 3 (B) |
| Avena | Ruben Davila | CTO | 3 | technical-integration | 3 (B) |
| Bradesco Saude | Giuliano Borro | Superintendente Executivo de Operações & Inovação | 2 | product | 1 |
| Bradesco Saude | Labruna Vieira | CIO / Head of IT | 3 | technical-integration | 1 |
| Bradesco Saude | Maria Beatriz P. | Superintendente Executiva | 3 | referral | 1 |
| Bradesco Saude | Silvio Cardoso | Coordenador Gestão de Saúde | 3 | retention | 3 |
| Clinica Alemana | Loreto Bezamat | Digital and Transformation Head | 1 | product | 2 |
| Clinica Alemana | Bernd Oberpaur | Médico Director | 2 | referral | 2 |
| Clinica Alemana | Daniela Riquelme Herrera | Digital Product Manager | 3 | product | 2 |
| Clinica Alemana | Eveling Eisele | Nutricionista Coordinadora | 3 | retention | 2 |
| Clinica Alemana | Josefa Torretti Pierattini | Product Manager de Innovación | 3 | product | 2 |
| Clinica Alemana | Kevin Munoz Pena | Nutricionista Coordinador | 3 | retention | 2 |
| Clinica Alemana | Mathias Anwandter | Chief Executive Officer | 3 | referral | 2 |
| Clinica Alemana | Vicente Anich Tricio | Product Ops Lead | 3 | product | 2 |
| Clinica Anglo Americana | Daniela Cuba | Jefa de Experiencia al Paciente( Head of Patient Experience) | 2 | retention | 1 |
| Clinica Anglo Americana | Gonzalo Garrido-Lecca | Deputy General Manager | 2 | product | 1 |
| Clinica Anglo Americana | Luciano Poggi | Minimally Invasive and Bariatric Surgery. | 3 | referral | 3 |
| Clinica Anglo Americana | Nandy Rubí Merino Amaral | Jefe de Desarrollo Prestacional - TI | 3 | technical-integration | 1 |
| Clinica Santa Maria | Cristian Gabella | Médico Coordinador Programas Ambulatorio - Medicina Preventiva | 1 | retention | 2 |
| Clinica Santa Maria | Jose Mozo Moreno | Director Médico Áreas Ambulatorias y Apoyo | 1 | retention | 2 |
| Clinica Santa Maria | Carolina Asenjo | Medical Director | 2 | referral | 2 |
| Clinica Santa Maria | Rafael Luengas Tello | Jefe de Cirugía Esofagogástrica y Bariátrica | 2 | retention | 3 |
| Clinica Santa Maria | Ismael Court | Cirugia Bariátrica-Metabólica y Gastroesofágico Benigno. Clinica Sant… | 3 | referral | 3 |
| Clinica Santa Maria | Jose Valenzuela Bozinovich | General Manager | 3 | referral | 2 |
| Clinica del Occidente | Andres Gomez Gonzalez | General Manager | 3 | referral | 2 |
| Clinica del Occidente | Edgar Ruiz | Director general | 3 | referral | 3 (B) |
| Fundacion Valle del Lili | Jorge Madrinan | Director Médico y Académico | 2 | referral | 3 (C) |
| Fundacion Valle del Lili | Martha De Mesa Duque | Jefe Departamento de Nutrición | 2 | retention | 3 (B) |
| Fundacion Valle del Lili | Valentina Marin Betancourth | Jefe del Servicio de Endocrinología/ Educadora en Diabetes, Entrenado… | 2 | retention | 3 |
| Fundacion Valle del Lili | Marcela Granados Sánchez | Directora general | 3 | referral | 1 |
| Grupo Sabin (Sabin Clinic) | Claudio Laudeauzer | CIO / IT Corporate Manager | 3 | technical-integration | 2 |
| Grupo Sabin (Sabin Clinic) | Lidia Abdalla | Chief Executive Officer | 3 | referral | 2 |
| Hapvida NotreDame Intermedica | Diego De Souza Carvalho | Head Nacional | 1 | retention | 1 |
| Hapvida NotreDame Intermedica | Manuela Dantas, MSc. | Diretor Corporativo - Saúde Digital | 1 | product | 1 |
| Hapvida NotreDame Intermedica | Mauricio Rosalem | Group Product Manager / Produtos Digitais - Medicina Preventiva e Dia… | 1 | product | 3 |
| Hapvida NotreDame Intermedica | Adria Mara Paiva Candido | Diretora Executiva de Resolução, Experiência do cliente e Operações | 2 | product | 1 |
| Hapvida NotreDame Intermedica | Ana Carolina Camara De Moura - | Diretor Corporativo Clinicas Médicas | 2 | retention | 1 |
| Hapvida NotreDame Intermedica | Benito Palma | Gerente de Gestão de Saúde - NotreDame Saúde | 2 | retention | 3 |
| Hapvida NotreDame Intermedica | Fabiano Leoni | Diretor executivo | 2 | product | 1 |
| Hapvida NotreDame Intermedica | Isadora Rufino | Diretor | 2 | retention | 1 |
| Hapvida NotreDame Intermedica | Italo Holanda | Gerente Médico Nacional de Telemedicina e Telessaúde Eletiva | 2 | retention | 3 |
| Hapvida NotreDame Intermedica | Layla Machado | Diretora Corporativa / Produtos & Inteligência de Mercado | 2 | product | 1 |
| Hapvida NotreDame Intermedica | Luiz Carvalho | Executive Director of Product & Technology | 2 | product | 1 |
| Hapvida NotreDame Intermedica | Camila Prado | Diretora de Operacões de Credenciamento | 3 | referral | 3 (B) |
| Hapvida NotreDame Intermedica | Cidéria Barbosa da Costa | Vice-presidente de operações | 3 | referral | 1 |
| Hapvida NotreDame Intermedica | Cynthia Nunes | Diretora de Operações - Clinicas Médicas | 3 | retention | 3 (B) |
| Hapvida NotreDame Intermedica | Diécson Citadin Raupp | Diretor de Negociação com a Rede Assistencial | 3 | referral | 3 (B) |
| Hapvida NotreDame Intermedica | Felipe Arantes | Diretor de Tecnologia e Inovação / Grupo Hapvida NotreDame Intermédica | 3 | technical-integration | 1 |
| Hapvida NotreDame Intermedica | Felipe Nobre | VP de Estratégia | 3 | referral | 1 |
| Hapvida NotreDame Intermedica | Filipe Mesquita | Diretor de Transformação | 3 | referral | 1 |
| Hapvida NotreDame Intermedica | Jorge Pinheiro | CEO | 3 | referral | 3 (B) |
| Hapvida NotreDame Intermedica | José Yamashiro | Diretor Executivo | 3 | referral | 3 (B) |
| Hapvida NotreDame Intermedica | Luccas Augusto Adib | Chief Executive Officer | 3 | referral | 1 |
| Hapvida NotreDame Intermedica | Paulo Henrique Souza De Melo | diretor corporativo de fidelização médica | 3 | referral | 3 (B) |
| Hapvida NotreDame Intermedica | Vanessa Lacerda Fagundes | Diretora Corporativa de Credenciamento | 3 | referral | 3 (B) |
| Hospital Aleman | Rudolf Von Buxhoeveden | Vice-Director Médico | 1 | retention | 2 |
| Hospital Aleman | Juan Manuel Rosa | Jefe de Informática Médica | 2 | product | 1 |
| Hospital Aleman | Maria Paz Menendez | Gerente de Gestión Asistencial | 2 | retention | 2 |
| Hospital Aleman | Hernan Sandro | Director General | 3 | referral | 2 |
| Hospital Aleman | Luciano Andres De Rosa | Jefe de Programación y Desarrollo de Sistemas Clínicos y Web | 3 | technical-integration | 1 |
| Hospital Alemao Oswaldo Cruz | Ana Claudia Takahashi | Diretora de negócios | 2 | product | 1 |
| Hospital Alemao Oswaldo Cruz | Denise Ferreira | Coordenadora de Atenção Primária | 2 | retention | 3 |
| Hospital Alemao Oswaldo Cruz | Maria Toledo | Gerente de Estratégia, Inovação, Parcerias | 2 | product | 2 |
| Hospital Alemao Oswaldo Cruz | Roberto Betti | Diretor Clinico do Hospital Alemão Oswaldo Cruz | 2 | referral | 2 |
| Hospital Alemao Oswaldo Cruz | Adriane Gil | Gerente de Nutrição | 3 | retention | 2 |
| Hospital Alemao Oswaldo Cruz | Andrea de Souza | Diretora Executiva de Operações / Gestão Estratégica de Hospitais | 3 | referral | 1 |
| Hospital Alemao Oswaldo Cruz | Cristiane Hanasihiro | Coordenadora de Nutrição | 3 | retention | 3 (C) |
| Hospital Alemao Oswaldo Cruz | Glaucia Rodrigues | Coordenadora de Nutrição Clínica | 3 | retention | 2 |
| Hospital Alemao Oswaldo Cruz | Graca Camara | Psicologa do Centro de Diabetes e Obesidade- COD | 3 | referral | 3 |
| Hospital Israelita Albert Einstein | Carlos Pedrotti | Head of Telemedicine | 1 | product | 3 |
| Hospital Israelita Albert Einstein | Ana Beck | Clinical Director | 2 | referral | 3 (C) |
| Hospital Israelita Albert Einstein | Maryana Cartaxo | Integrated Care Medical Coordinator | 2 | retention | 2 |
| Hospital Israelita Albert Einstein | Priscila Barsanti | Gerente de Nutrição | 2 | retention | 3 |
| Hospital Israelita Albert Einstein | Rafael Ornelas | Diretor Atenção Primária à Saúde e Rede Assistencial | 2 | retention | 3 |
| Hospital Israelita Albert Einstein | Renata Paluello | Gerente Atenção Primária e Rede | 2 | retention | 3 |
| Hospital Israelita Albert Einstein | Artur Codeco | Medical Director | 3 | referral | 3 (C) |
| Hospital Israelita Albert Einstein | Gustavo Cunha | Coordenador de Soluções Saúde Digital | 3 | product | 3 |
| Hospital Israelita Albert Einstein | Patricia Goldenstein | Vice-diretora Clínica | 3 | referral | 3 (C) |
| Hospital Israelita Albert Einstein | Thiago Correa | Medical Director | 3 | referral | 3 (C) |
| Hospital Italiano de Buenos Aires | Axel Beskow | Jefe de Sector de Cirugía Esofagogástrica y Bariátrica | 2 | retention | 3 |
| Hospital Italiano de Buenos Aires | Esteban Carlos Rochina | Jefe de departamento | 2 | retention | 1 |
| Hospital Italiano de Buenos Aires | Fabiana Russo Picasso | Jefa del Sector de Tiroides del Servicio de Endocrinologia y Metaboli… | 2 | retention | 3 |
| Hospital Italiano de Buenos Aires | Waldo H. Belloso | Jefe de Terra Nova, la Unidad de Innovación del Hospital Italiano de … | 2 | product | 1 |
| Hospital Italiano de Buenos Aires | Felipe Higuera | Médico Adscripto - Servicio de Cirugía General - Sección de Cirugía E… | 3 | referral | 3 |
| Hospital Italiano de Buenos Aires | Juan Carlos Tejerizo | Vicedirector operativo | 3 | referral | 1 |
| Hospital Italiano de Buenos Aires | Marcelo De Andrea | Sub Jefe de Ingeniería de Software | 3 | technical-integration | 1 |
| Hospital Italiano de Buenos Aires | Matias Antonini | Director de gestión | 3 | referral | 1 |
| Hospital Vozandes | Maria Jose Paredes Almeida | Jefa del Departamento de Nutrición y Dietética. | 2 | retention | 2 |
| Hospital Vozandes | Ximena Pacheco Cerda | CEO Gerente General | 3 | referral | 2 |
| Keralty / Colsanitas | Bianka Juliana Escobar Martínez | Directora de Producto | 2 | product | 1 |
| Keralty / Colsanitas | Juan Pablo Rueda Sánchez | Presidente Global de Salud | 2 | retention | 1 |
| Keralty / Colsanitas | Nicolas Arturo Salazar Sánchez | Presidente centros medicos Colsanitas | 2 | retention | 1 |
| Keralty / Colsanitas | Paula Garavito | Vice President of Business Development | 2 | product | 3 (B) |
| Keralty / Colsanitas | Adriana Milena Vásquez | Vicepresidente Corporativo de Operaciones de Aseguramiento | 3 | referral | 1 |
| Keralty / Colsanitas | Ivonne Orozco | CEO Keralty Colombia - Presidente Colsanitas | 3 | referral | 1 |
| Keralty / Colsanitas | Vladimir Torres Garcia | Director | 3 | product | 1 |
| Keralty / Colsanitas | Xiomara Buitrago Pereira | Director Plan Premium Eps Sanitas | 3 | product | 1 |
| Mettabolic | Dra Escaffi Medicina Interna | Fundadora Clínica Mettabolic | 2 | retention | 2 |
| NuClinic | Magdalena Farias | Médico Nutrióloga, Directora Médica | 1 | retention | 2 |
| Obesity Control Center | Angélica Martínez Miranda | CEO | 3 | retention | 1 |
| Obesity Health | Paola Bravo De Avila | Directora de Nutrición Clínica | 1 | retention | 2 |
| Obesity Health | Rey J. Romero Gonzalez | Director | 2 | retention | 1 |
| RD Saude | Bruno Pipponzi | Health Business VP | 1 | product | 1 |
| RD Saude | Daniel de Macedo | New Ventures Director | 2 | product | 1 |
| RD Saude | Talitha Zampieri | Head of Product System / Product Ops, Agility, Platform Products | 2 | product | 1 |
| RD Saude | Alexandre Lima | CTO / IT Director | 3 | technical-integration | 1 |
| RD Saude | Joao Carlos Cunha Jr | Director of Data & AI | 3 | technical-integration | 1 |
| RD Saude | Marcello De Zagottis | Chief Operating Officer | 3 | referral | 1 |
| RD Saude | Melissa Teixeira Cabral | Vice Presidente Operações de Farmácia | 3 | referral | 1 |
| RD Saude | Renato Raduan | CEO | 3 | referral | 1 |
| RedSalud | Arturo Aguilera Catalan | Gerente General Centros Médicos y Dentales | 2 | referral | 2 |
| RedSalud | Camila Icarte | Subgerente de Telemedicina | 2 | product | 3 |
| RedSalud | Diego Rueda Riveros | Chief Medical Officer | 2 | retention | 2 |
| RedSalud | Juan Pablo Pascual Beas | Director Médico Corporativo | 2 | retention | 2 |
| RedSalud | Pamela Aravena Rendic | Enfermera Jefe - Telemedicina | 2 | retention | 3 |
| RedSalud | Fiorella Fulgeri Iubini | Médico, Especialista en Nutrición, Nutriólogo | 3 | retention | 3 (B) |
| RedSalud | Javier Zavala Valdes | Director Médico Zonal | 3 | retention | 3 (B) |
| RedSalud | Sebastian Buzeta | Gerente General Clínicas RedSalud | 3 | referral | 2 |
| RedSalud | Sebastian Reyes Gloffka | Gerente General/CEO | 3 | referral | 2 |
| Rede D'Or Sao Luiz | Monica Pugliese | Corporate Director of Digital Health, Innovation and Artificial Intel… | 1 | product | 3 |
| Rede D'Or Sao Luiz | Eduardo Pingituro | Gerente Nacional de Atenção Primária à Saúde | 2 | retention | 3 |
| Rede D'Or Sao Luiz | Ana Barra | Diretora Médica Nacional de Nefrologia | 3 | referral | 2 |
| Rede D'Or Sao Luiz | Carina Morelo | Coordenadora de Operações - Ambulatórios de Atenção Primária | 3 | retention | 3 |
| Rede D'Or Sao Luiz | Paulo Moll | CEO | 3 | referral | 2 |
| Telemedicina Morsch | Jose Morsch | CEO | 2 | product | 2 |
| Telemedicina Morsch | Marco Antônio Regis | CTO - Telemedicina Morsch | 3 | technical-integration | 3 (B) |
| Unimed Curitiba | Kenny Regina | Coordenadora Médica - APS | 1 | retention | 2 |
| Unimed Curitiba | Marcos Filho | Gerente de Atenção Primária á Saúde | 1 | retention | 3 |
| Unimed Curitiba | Márcio Belmonte da Costa Pinto | Head de TI | 3 | technical-integration | 1 |
| Unimed Curitiba | rached hajar traya Rachedht | Presidente | 3 | referral | 1 |
| Unimed Guarulhos | Rafaela Flamino | Superintendente Administrativa, Técnico e Operacional no Complexo Uni… | 3 | retention | 1 |

## WEAK — нужно решение Вадима

Vadim's rule from the checkpoint stands: the WEAK not taken on 2026-12-15 stay out. The table lists them in this order: the 9 new pass-3 WEAKs, then the 14 C2 rows, then the rest.

| Человек | Title | Группа | Почему на грани | Pass |
|---|---|---|---|---|
| Daniel Araya | Programa Obesidad y Sobrepeso | Clinica Santa Maria | Title places him in Santa Maria's obesity program, but the headline is his own pilates studio: likely the program's exercise instructor. | 3 |
| Renata Gomes | Gerente de Operações - Medicina Preventiva | Hapvida NotreDame Intermedica | Operations manager for Hapvida's preventive medicine, earlier its preventive-medicine nursing manager, located in Recife: a group seat would PASS, a regional one would FAIL; scope not shown. | 3 |
| Layla Wynny | Nutricionista Líder da Medicina Preventiva de Fortaleza | Hapvida NotreDame Intermedica | Lead nutritionist of Hapvida's preventive medicine in Fortaleza: a city seat the large-group rule fails, but the same nutrition-in-the-program profile as the RedSalud physicians Vadim took. | 3 |
| Cassia Notharangeli | Medico Ambulatório de Obesidade | Hapvida NotreDame Intermedica | Physician in a Hapvida obesity outpatient clinic: inside the program, but one unit, which the large-group rule fails. | 3 |
| Ana Maretti | Coordenadora de Bem-estar | Hospital Israelita Albert Einstein | Wellbeing coordinator at Einstein with a population-health and corporate-health profile: Einstein's population-health service if it serves client companies, employee wellbeing if HR; not shown. | 3 |
| Renan Marangoni | Bariatric Sugery | Hospital Israelita Albert Einstein | Bariatric surgeon at Einstein's Goiania unit: in the obesity lane, but a unit practitioner, which the large-group rule fails. | 3 |
| Luis Grosembacher | Jefe de la Sección Diabetes del Servicio de Endocrinología | Hospital Italiano de Buenos Aires | Head of the diabetes section of Hospital Italiano's endocrinology service, where GLP-1 prescribing sits, but an empty profile with nothing beyond the headline. | 3 |
| Valentina Hormazabal Santis | Psicóloga Clínica (Especialista Bariátricos) | RedSalud | Clinical psychologist for bariatric patients at RedSalud: inside the obesity lane, but a practitioner seat the large-group rule fails. | 3 |
| Bruno Campos | Cirurgia Bariatrica e Metabólica e Cirurgia Geral | Rede D'Or Sao Luiz | Bariatric and metabolic surgeon at Rede D'Or in Rio: in the obesity lane, but a hospital practitioner, which the large-group rule fails. | 3 |
| Xenia Tirado Huatay | Medical Director | Auna / Clinica Delgado | Rule C2 (medical director, unit not shown): Auna medical director with a health-services management profile; a group seat would PASS, a clinic seat would FAIL. | 3 (C) |
| Rubens Filho | Clinical Director | Hospital Israelita Albert Einstein | Rule C2 (medical director, unit not shown): clinical director title, headline names no hospital or unit; Ana Beck holds the main hospital's seat. | 3 (C) |
| Pedro Vieira | Medical Director | Hospital Israelita Albert Einstein | Rule C2 (medical director, unit not shown): no headline; his interoperability-committee and health-tech venture background would make a group seat a product route-in. | 3 (C) |
| Eduardo Werebe | Medical Director | Hospital Israelita Albert Einstein | Rule C2 (medical director, unit not shown): no headline, thoracic-surgery background; referral only if the seat is group-wide. | 3 (C) |
| Ana Cavagnaro Lagreze | Chief Medical Officer | RedSalud | Rule C2 (medical director, unit not shown): CMO title at RedSalud, but the profile shows only family-medicine practice; group scope unconfirmed. | 3 (C) |
| Mariano Oyarzun | Director Médico RedSalud | RedSalud | Rule C2 (medical director, unit not shown): RedSalud medical director, co-founder of a health app (Drapp); a group role would PASS, a center seat would FAIL. | 3 (C) |
| Alexis Cerda Bizama | Medical Director | RedSalud | Rule C2 (medical director, unit not shown): headline names only RedSalud; a center seat would FAIL, a group seat would PASS. | 3 (C) |
| Cristian Gonzalez Valdes | Medical Director | RedSalud | Rule C2 (medical director, unit not shown): RedSalud medical director with no usable headline, earlier a zonal director at IntegraMedica; current seat not visible. | 3 (C) |
| Magdalena Galarce Pardo | Medical Director | RedSalud | Rule C2 (medical director, unit not shown): care-model innovation and health-strategy profile; RedSalud center or group seat not visible. | 3 (C) |
| Clara Fontana | Diretora Médica | Rede D'Or Sao Luiz | Rule C2 (medical director, unit not shown): Rede D'Or medical director with no headline, earlier medical manager at Hospital Sao Luiz; the current seat is not shown. | 3 (C) |
| Bruno Stuchi | Medical Director | Rede D'Or Sao Luiz | Rule C2 (medical director, unit not shown): headline names only Rede D'Or, earlier medical consultant at Orizon; group or hospital seat not visible. | 3 (C) |
| Matheus Righi | Medical Director | Rede D'Or Sao Luiz | Rule C2 (medical director, unit not shown): Rede D'Or medical director for quality and accreditation; corporate quality would be group-level, a hospital seat would FAIL. | 3 (C) |
| Erik Cortina | Medical Director | Rede D'Or Sao Luiz | Rule C2 (medical director, unit not shown): headline names only Rede D'Or, ICU career; a group seat would PASS, a hospital seat would FAIL. | 3 (C) |
| Yuri Barnabe | Medical Director | Rede D'Or Sao Luiz | Rule C2 (medical director, unit not shown): headline names only Rede D'Or Sao Luiz, earlier medical manager there; group or hospital seat not visible. | 3 (C) |
| JOSÉ MENDONÇA | Diretor executivo | Amil | Executive director at Amil, earlier executive director at UnitedHealth Group; function not shown. | 1 |
| Miguel Sarria Marmolejo | Centro de Bienestar AUNA (CBA) - Coordinador Médico | Auna / Clinica Delgado | Medical coordinator of Auna's wellness center: a preventive lane if the center serves patients or plan members, not if it is staff occupational health (his background). | 2 |
| Giancarlo Pitta Destefano | Product Manager | Auna / Clinica Delgado | Product manager title at Auna, but the profile is marketing, loyalty and retention (PPL-3: retention and CRM 0/44). | 2 |
| Carmen Carbajal Zevictcovich | Product Manager | Auna / Clinica Delgado | Head of product for Auna Oncosalud, the oncology plan: a product seat, but the plan is oncology, not weight. | 2 |
| Josue Diaz Martinez | Manager of Products | Auna / Clinica Delgado | Products manager in Mexico City with an insurance-product background: Auna Mexico (a country role the rule FAILs) or group product, not shown. | 2 |
| Abraham Galan | Chief Technology Officer | Auna / Clinica Delgado | CTO title at Auna, earlier CIO of Farmacias del Ahorro, located in Mexico City: likely the Auna Mexico seat, a country role; group-level would make him technical-integration. | 2 |
| Joaquín Coronado Ramírez | Head of Backend Development | Avena | Head of backend at Avena: a third engineering lead, over the card's two per company (the CTO and the mobile lead are PASS). | 3 (B) |
| Fabiano Alencar | Superintendente | Bradesco Saude | Superintendent at Bradesco Saude with an in-house career, function not shown; referral if the seat is health management. | 1 |
| Gustavo Mollica Duarte | Superintendente | Bradesco Saude | Superintendent at Bradesco Saude with no function or history shown. | 1 |
| Sylvio Vilardi | Diretor | Bradesco Saude | Director at Bradesco Saude, a statutory-level title, but the profile is empty and the function is not shown. | 1 |
| Jorge Roque Espinosa | Médico Jefe | Clinica Alemana | Headline says deputy medical director at Clinica Alemana (a hospital-wide seat), but an empty profile and a pediatric ICU specialty. | 2 |
| Valeria Piwonka Santo | Medical Director | Clinica Santa Maria | Medical director title with a clinical-nutrition background (ex head of a nutrition support unit), but Carolina Asenjo holds Santa Maria's medical director seat; employer unconfirmed. | 2 |
| DIANA RUIZ | Business Development Director | Clinica del Occidente | International BD director placed at Clinica del Occidente by the export, but her headline names no employer: partnerships lane if she is there. | 1 |
| Lucas Correia dos Santos | CTO | Hapvida NotreDame Intermedica | CTO title at Hapvida, but the headline names CPO, real-estate and iGaming investing and no Hapvida role: confirm before sending. | 1 |
| Diego Waksman | CIO | Hospital Aleman | CIO of Hospital Aleman for the second engineering slot, but the profile is empty. | 1 |
| Gilberto Gambaroto | CEO | Hospital Alemao Oswaldo Cruz | CEO title at Hospital Alemao Oswaldo Cruz on an empty profile: referral if the person is real. | 1 |
| Ralf Karbstein | Medical Coordinator | Hospital Alemao Oswaldo Cruz | Medical coordinator for medical practices and internal medicine at HAOC: clinical governance near clinical operations, but the scope reads as one department. | 2 |
| Renata David | MD | Hospital Alemao Oswaldo Cruz | Physician with a medical strategy, physician engagement and clinical governance headline; her HAOC function is not shown (title MD only). | 2 |
| VERONICA GABRIELA ROLDAN | Jefe de departamento | Hospital Italiano de Buenos Aires | Head of the humanization and quality department at Hospital Italiano (patient-experience side); empty profile. | 1 |
| LEONARDO GUILLERMO GARFI | Vicedirector | Hospital Italiano de Buenos Aires | Vice-director at Hospital Italiano, a senior seat, but the profile is empty and the scope is not shown. | 1 |
| Daniel Carrillo | Director de canal de servicio | Keralty / Colsanitas | Director of Keralty's service channel who earlier ran its virtual channel: could own the member app, but the profile reads brand and customer service. | 1 |
| TATIANA LORENA MATIZ IBARRA | Regional Scientific Director | Keralty / Colsanitas | Physician executive with a population-health profile, but the seat is a regional scientific directorate, which the large-group rule fails. | 1 |
| MARIO ALBERTO GIRON BLANCO | Director de medición y seguimiento | Keralty / Colsanitas | Director of measurement and follow-up at Keralty: population-health adjacent if it tracks health outcomes, the profile does not say. | 1 |
| Kelly Rocio Chacon Acevedo | Director proyectos en salud | Keralty / Colsanitas | Director of health projects at Keralty could run care programs, but the profile is empty. | 1 |
| Lina Paola Poveda Rodriguez | Director de operaciones de bienestar y calidad de vida | Keralty / Colsanitas | Director of wellbeing and quality-of-life operations at Keralty: member wellness if it sits in the member business, employee wellbeing if HR. | 1 |
| Luisa Fernanda Trujillo | Vicepresidente sistemas de informacion | Keralty / Colsanitas | Group VP of information systems at Keralty, the natural integration lead, but the profile is empty. | 1 |
| João Marcelo Costa | CIO | RD Saude | CIO of RD Saude, over the two-engineering-lead limit (CTO and the Data and AI director already PASS). | 1 |
| Ubiratan Rios | Diretor técnico | RD Saude | Technical director at RD Saude with a chemistry background, likely the pharmacy-technical seat; empty profile. | 1 |
| Clecio Chiamulera | Director | Unimed Curitiba | Director at Unimed Curitiba with no function shown; the cooperative's elected directors include the health-provision seat. | 1 |
| Alex Gouvea | Diretor executivo | Unimed Curitiba | Executive director at Unimed Curitiba, a top management seat, but the profile is empty. | 1 |
| Priscilla Pra | Médica Focal | Unimed Curitiba | Telehealth physician (medica focal) at Unimed Curitiba: a practitioner close to remote follow-up, but no program role shown. | 2 |
| Joao Gatti | Diretor | Unimed Guarulhos | Director at Unimed Guarulhos, a mid-size cooperative; empty profile, function not shown. | 1 |
| Unimed Sobral Arcanjo | Presidente unimed sobral | Unimed Sobral | President of Unimed Sobral would own the decision at a small cooperative, but the account is named after the cooperative and empty; identity unconfirmed. | 1 |

## Кого оставили за бортом: пулы

`skipped-detail.md` lists 456 people not sent, 169 of them senior. Most of them fall into its "other" pool, so the pools below are built from the FAIL reasons. Status after Vadim's 2026-12-15 decisions:

- **Taken:** pass-1 pool B (health-plan network and physician-relations directors) and pass-2 pool G (Auna country heads for Mexico and Colombia).
- **Closed by Vadim:** pools F, H and I (single-hospital directors, center directors and department heads).
- **Open:** A, C, D and E from pass 1, plus two new ones from pass 3.

| Пул | Людей | Кто (3-5 имён) | Предлагаемый angle | Что нужно поменять в гипотезе, чтобы их взять |
|---|---|---|---|---|
| D. Regional roles at large groups (pass 1) | 24 | Mario Netto (Hapvida, regional credentialing RJ), Luciana Ribeiro (Bradesco Saude, SP network management), Cesar Werner and Rodrigo Ravelli (Bradesco regional superintendents), Annie Cazassus (Rede D'Or Para) | referral | Allow regional network and credentialing directors as referral. This contradicts the large-group rule. **Recommended only for Mario Netto and Luciana Ribeiro**, the regional halves of the network pool Vadim took |
| A. Strategy, planning, admin and data executives (pass 1) | ~45, mostly Keralty and Hapvida | Michel Portas (strategy), Thiago Alves (planning, FP&A), Vivi Dutra (performance and strategy), Denise Cordeiro (strategy and analytics) | referral | Allow non-clinical strategy and admin seats as referral (PPL-3: non-clinical operations 0/55). Not recommended |
| C. IT beyond two leads per company (pass 1) | 4 senior | Jorge Andrade Neto and David Zanotelli (Hapvida IT directors), Joao Marcelo Costa (RD Saude CIO, WEAK), Abraham Galan (Auna CTO, WEAK) | technical-integration | Lift the two-engineering-lead limit (PPL-3: engineering 1/90). Not recommended |
| E. Customer experience and relationship (pass 1) | 6 | Luciana Comenale (Hapvida omnichannel), Joao Torres Neto (Hapvida scheduling), Litiza Bernardes (Amil after-sales), Pamella Padilla (Bradesco concierge) | referral | Treat CX as referral. The card lists customer service as "not the buyer". Not recommended |
| J. Hospital and unit nutrition leads at large groups (new) | 9 | Jessica Franca, Amanda Barros, Edson Calandrini (Hapvida hospitals), Ana Honorio (Einstein, Hospital Ipiranga), Glaucia Amaral (Einstein Goiania) | referral | Allow unit nutrition coordinators at large groups as referral. These are inpatient nutrition seats, not the weight program. Not recommended |
| K. Employee wellbeing and HR "bienestar" (new) | 8 | Loreto Salinas (Clinica Alemana), Patricia Velarde (Auna), Francisca Rojas Ulloa (RedSalud), Piedad Carrillo (Colsanitas physician wellbeing) | none | They serve staff, not patients. The card's HR exclusion stands. Not recommended |

Add by name, no new round: `python3 scripts/outbound_pack.py promote --campaign 2026-12-14-latam-glp1-programs --names "Mario Netto; Luciana Ribeiro" --angle referral --pool D`

## Top concerns

- **Rule C1 rests on one fact that the card does not carry.** The card names no obesity or metabolic center site for any large group, so I applied C1 with the evidence in my inputs:
  - **Auna:** the QC report places the center at Clinica Delgado in Miraflores, Lima. Lenin Mogollon heads Auna Clinica Miraflores, which is Auna's Piura clinic (his earlier role was at EsSalud Piura). He is now FAIL, the same as the other three Auna site heads (Rosa Calle in Piura, Saulo Cavero at Vallesur, Juan David Sanchez at Doctors Hospital Monterrey).
  - **Einstein:** I kept the four directors whose headline names the main hospital as PASS referral: Ana Beck, Patricia Goldenstein, Thiago Correa and Artur Codeco. This rests on the pass-2 program note that the main hospital runs Einstein's obesity program. The QC did not dispute that note, but this pass could not re-check it.
  - **Rede D'Or:** no hospital is named as an obesity-center site, so every Rede D'Or hospital head stays FAIL.
  - If Vadim's line "single-hospital directors stay out" is meant without the carve-out, the four Einstein rows go to FAIL. Einstein would still send 6.
- **There is still no named obesity-center lead at the large hospital groups.** The program-title enrich gave Rede D'Or its first program-side people: Monica Pugliese (corporate digital health) and Eduardo Pingituro (national primary care). It gave Einstein Carlos Pedrotti (Telemedicine Center) and Rafael Ornelas (primary care and network). It found bariatric surgeons, a program assistant and a student monitor, but no coordinator of an obesity center at Einstein, Rede D'Or or Hapvida. Grupo Sabin got no new rows. It still sends only its CEO and CIO, with nobody from the Sabin Clinic team that the card names as the program owner.
- **11 IN companies have nobody to send (of the 39 IN on the shortlist; NOT-IN and HELD companies are not counted):**
  - 9 with nobody on the list: MedFlow Peso, Obesity Solutions, Instituto GL, NIRC, OCMI, Trivita Salud, Clinica Bupa Santiago, Unimed Marilia and DPSP.
  - Liti: both of its people are registry exclusions, already contacted from katya.
  - Unimed Sobral: its one person is WEAK, an account named after the cooperative with an empty profile.
- **Accounts with no route-in below C-level:**
  - Clinica del Occidente sends its director general and its general administrator. The only candidate below them is Diana Ruiz (BD, WEAK, employer unconfirmed).
  - Grupo Sabin sends CEO and CIO only.
  - Althera, Mettabolic, NuClinic and Obesity Control Center send one founder or medical lead each, which fits their size.
- **WEAK went from 47 to 56 with the new people.** Five of the 9 new WEAKs are obesity-lane practitioners or city seats at large groups: the bariatric surgeons at Einstein Goiania and Rede D'Or, the Hapvida obesity-clinic physician, the RedSalud bariatric psychologist and the Hapvida preventive-medicine nutrition lead in Fortaleza. They have the same profile as the RedSalud nutrition physicians Vadim took, and are the strongest WEAKs for a second look.
- **Two judgment calls to check:**
  - Carmen Morales Arellano (Auna population health, PASS P2): I read her "regional" title as cross-country, as in Auna's OneTech product titles. If it means a region of Peru, she FAILs.
  - Milagros Castanos (Auna product manager with a medical-audit headline) stays PASS, while the Rede D'Or medical auditor stays FAIL. Their current titles differ: product team against internal audit.
- **Avena is now sent with three people:** CEO, CTO and mobile lead. The CEO and CTO are located in San Francisco (`geo:nick`). The company stays on katya by Vadim's decision.

## Vadim — please confirm

1. Список SEND (159 человек: 110 approved at the checkpoint minus 3 removed by the consistency pass, plus 23 from your decisions and 29 new)?
2. WEAK (56): кого берём? The strongest new ones are Layla Wynny and Cassia Notharangeli (Hapvida preventive nutrition and the obesity clinic), Renata Gomes (Hapvida preventive-medicine operations, scope not shown), Luis Grosembacher (Hospital Italiano diabetes section, empty profile) and Ana Maretti (Einstein wellbeing, population-health profile). The 14 C2 medical directors stay out unless you take them as referral.
3. Пулы: какие берём? My recommendation: only Mario Netto and Luciana Ribeiro from pool D, as the regional end of the network pool. Every other open pool: no.
4. Кеп: no company is near 30 (Hapvida 23/30), so nothing needs raising.
5. Rule C1 at Einstein: keep the four main-hospital directors as referral (the carve-out), or FAIL them under "single-hospital directors stay out"?
