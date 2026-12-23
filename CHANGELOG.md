# Journal des modifications / 更新记录

Qui fait quoi / 人机分工 : les contenus, les choix et les validations viennent de la présidente de l'A.H.A. (humain) ; la rédaction des pages, les traductions EN/ES/RU/AR, la mise en page et les vérifications techniques sont faites par Claude (IA), puis relues par l'association. 内容、决定与审核由协会主席负责（人）；网页编写、英西俄阿翻译、排版和技术检查由 Claude（AI）完成，再由协会审阅。

Le détail de chaque version est dans l'historique Git (un commit par modification). 每次修改的细节见 Git 提交记录。

## 2026-12-23 — Partenaires : trois groupes, prêts à accueillir de nouveaux partenaires / 合作方分为三组，便于日后增加（validé par la Présidente / 主席批准）
- Trois groupes (Éducation et jeunesse, Culture et arts, Solidarité) dans les six langues ; un groupe vide n'est pas affiché. Textes des partenaires inchangés.
- 六语分为三组（教育与青年、文化与艺术、公益与关怀）；没有成员的组不显示。合作方介绍文字未改动。
- Les liens vers les sites des partenaires s'affichent un par un, après leur accord signé (`PARTNER_SIGNED` dans `tools/generate.py`).
- 合作方网站链接在对方签署同意书后逐一显示（`tools/generate.py` 中的 `PARTNER_SIGNED`）。

## 2026-11-30 — Statistiques : clics et QR codes, toujours sans cookie / 统计：点击与二维码来源，仍不用 Cookie（validé par la Présidente le 2026-12-01 / 主席 12-01 批准）
- Texte « cookies » du pied de page (six langues) et des mentions légales mis à jour. 页脚（六语）和法律声明的 Cookie 说明已更新。
- `stats.js` : compte de façon anonyme les clics sur les formulaires (par bouton), e-mails, copies d'adresse, fenêtre d'abonnement, changement de langue, liens externes ; les campagnes `?utm_campaign=` (QR codes) ; les pages lues jusqu'au bas ; les pages introuvables. Aucun cookie, aucun stockage local, aucune donnée personnelle.
- `stats.js`：匿名统计表单（按按钮区分）、邮箱、复制邮箱、订阅小框、切换语言、外部链接的点击；`?utm_campaign=` 活动来源（二维码）；读到页底的页面；找不到的页面。不用 Cookie，不在浏览器存数据，不收个人信息。

## 2026-11-25 — Pied de page : ajustements / 页脚微调
- Bureau en Chine (Wuhan) et son e-mail sur une seule ligne (écrans larges) ; l'aide au zoom passe dans « Transparence », après les statuts. Aucun texte modifié.
- 中国联络处（武汉）与邮箱同一行（宽屏）；放大提示移到“信息公开”栏，章程一句之后。文字未改动。

## 2026-11-25 — Pied de page en quatre colonnes (option C) / 页脚改为四栏（方案 C）
- Quatre colonnes équilibrées : Association | Contact | Transparence | Mentions légales (titre-lien, avec la phrase sur les cookies et l'aide au zoom). Aucun texte modifié.
- 四栏平衡：协会登记｜联系｜信息公开｜法律声明（标题即链接，下放 Cookie 说明和放大提示）。文字未改动。

## 2026-11-25 — Optimisations techniques groupées, sans changement de texte / 技术优化合并发布（未改任何文字）
- Polices hébergées sur le site (plus d'appel à Google Fonts) : lisibles depuis la Chine (WeChat) et aucune adresse IP de visiteur transmise à un tiers (RGPD). Police chinoise des titres : un sous-ensemble par page, mis à jour automatiquement.
- 字体改为本站自托管，不再请求 Google 字体：中国大陆微信可正常显示，访客 IP 不外传（GDPR）。中文标题字体每页一个子集，自动更新。
- Photos en WebP (environ 30 % plus légères), dimensions déclarées, photo d'accueil chargée en priorité. / 照片改用 WebP（约轻 30%），声明尺寸，首页大图优先加载。
- Accessibilité : en-tête du site regroupé dans un seul repère, ordre des titres corrigé (pages Actions et Gouvernance, pied de page) ; audit axe-core WCAG 2.1 AA : 0 erreur. Aspect visuel inchangé. / 无障碍：页眉结构统一，标题层级修正；axe-core WCAG 2.1 AA 检查 0 问题；外观不变。
- Outils de gestion : `tools/selfcheck.js` (348 contrôles avant publication), `docs/自检清单-autocontrole.md`, `docs/用语表-glossaire.md` (textes approuvés, 6 langues, généré par `tools/glossary.py`), `tools/fonts.py`. robots.txt exclut /docs/ et /tools/.
- 管理工具：自检脚本（348 项）、自检清单、六语已核准用语表（自动生成）、字体工具；robots.txt 不收录 /docs/ 与 /tools/。

## 2026-11-25 — Police chinoise de la devise / 中文红字引语字体统一
- La devise « 阴阳相济，冲气为和。 » s'affiche entièrement dans la même police (certains caractères manquaient au sous-ensemble de police et s'affichaient dans une autre).
- 红字引语"阴阳相济，冲气为和。"现在整句使用同一字体（之前部分字未包含在网页字体子集里，显示成了另一种字体）。

## 2026-11-25 — Abonnement : petite fenêtre sur la page / 订阅：本页小框
- « Lettre d'information » (haut de page) ouvre une petite fenêtre : écrire à ahaparis@outlook.com avec l'objet « Abonnement », bouton de copie de l'adresse, lien vers le formulaire. Sans quitter le site ni dépendre de Microsoft. Choix de la Présidente (option B), textes zh/fr validés.
- 顶栏"订阅通讯"在本页弹出小框：发邮件至 ahaparis@outlook.com，标题写"订阅"；可复制邮箱，并附登记表链接。不跳转、不依赖微软。会长选定方案 B，中法文字已确认。

## 2026-11-25 — Bandeau « Nous rejoindre » équilibré / "参与"四栏对称
- Les quatre colonnes ont la même structure (titre, texte, bouton) et leurs boutons sont alignés ; la mention de confidentialité, l'adresse e-mail, le bouton de copie et le modèle sont réunis sur une ligne centrée en dessous. Choix de la Présidente (option A), aucun texte modifié.
- 四栏结构一致、按钮对齐；隐私说明、邮箱、复制按钮和申请模板移到四栏下方居中一行。会长选定方案 A，文字未改。

## 2026-11-25 — Mobile : plus de débordement horizontal ; bouton « Nous soutenir » / 手机不再左右溢出；"支持我们"按钮
- Avec un grand texte (réglage WeChat ou téléphone), la page ne déborde plus à droite ; les titres chinois ne se coupent qu'entre les expressions (plus de coupure dans « 热爱 »).
- 字体放大时页面不再左右溢出；中文标题只在词组之间换行（不再把"热爱"拆开）。
- Le bouton rouge « Nous soutenir » en haut de page (et dans le menu mobile) ouvre le formulaire de la langue, comme l'adhésion. 顶栏红色"支持我们"按钮（含手机菜单）改为直接打开本语言表单。

## 2026-11-25 — Adhésion et contact : formulaire en ligne / 入会与联系：在线登记表
- Les boutons Adhérer, Nous écrire, Devenir bénévole, Recevoir nos nouvelles et « Lettre d'information » ouvrent le formulaire « Adhésion et contact » de la langue de la page (langue + anglais ; zh et en partagent le formulaire chinois-anglais). Validé par la Présidente.
- 入会、联系我们、成为志愿者、订阅动态和"订阅通讯"按钮改为打开本页语言的"入会与联系登记"表单（中文页与英文页共用中英表单）。经会长批准。
- L'adresse e-mail et le modèle copiable restent en secours. 邮箱和可复制模板保留作备用。

## 2026-11-25 — Adhésion : entrée qui fonctionne dans WeChat
- Le bouton d'adhésion ouvre seulement l'adresse (le sujet/corps codé s'affichait en clair dans le navigateur WeChat).
- Ajout : adresse visible + bouton « copier », modèle de demande dépliable + bouton « copier le modèle » (libellés validés par la Présidente, six langues). Étape suivante : formulaire Microsoft Forms du compte de l'association.

## 2026-11-25 — Dates en toutes lettres et aide pour agrandir le texte (validé par la Présidente)
- Dates des actualités écrites selon l'usage de chaque langue (2025 年 5 月 25 日 ; 25 mai 2025 ; 25 May 2025 ; 25 de mayo de 2025 ; 25 мая 2025 г. ; 25 مايو 2025).
- Pied de page : phrase indiquant comment agrandir le texte avec le zoom du téléphone ou du navigateur, six langues.

## 2026-11-25 — Dates et étiquettes plus lisibles (option 2 validée, partie visuelle)
- Dates des actualités 12,8 → 16 px gras ; en mode sombre rouge plus clair (contraste 5,3 → 8,0 : 1). Étiquettes 11,5 → 13,6 px. Format des dates et phrase de pied de page : en attente de confirmation (SK13).

## 2026-11-25 — Chinois : « 执行 » → « 承办 » pour l'A.I.E.C.
- zh uniquement (SK12), mot confirmé par la Présidente : 4 occurrences (actions, cartes musique, actualité 25.05.2025, ligne partenaire). « 执行主席 » (titre) inchangé.

## 2026-11-25 — Titre de la carte Aînés · Solidarité (validé par la Présidente)
- Titres choisis et confirmés par la Présidente, six langues : « Relier les besoins aux mains tendues » / 让需要与帮助相遇 / Connecting needs with helping hands / Unir las necesidades con manos tendidas / Соединяя нужду с протянутой рукой / نَصِلُ الحاجةَ باليدِ الممدودة. Sous-titre inchangé.

## 2026-11-25 — Accueil plus court et plus léger (étude lecture mobile, 1re vague)
- A : mission en une phrase + devise ; texte des valeurs déplacé sur gouvernance.html ; « Adhérer gratuitement » rejoint le bandeau #engager (4 colonnes).
- B : cartes d'actions de l'accueil sans grande image sur téléphone, image plus basse sur ordinateur.
- C : section Contact fusionnée dans le pied de page de toutes les pages (ancre #contact conservée).
- G/H : sur téléphone, bouton « Nous soutenir » retiré de la barre du haut (repris dans le menu) ; menu replié derrière un bouton.
- I : zones cliquables d'au moins 24 px (WCAG 2.2, 2.5.8).
- J : police chinoise chargée seulement sur la page chinoise, limitée aux caractères des titres (FR 628 → 271 Ko ; ZH 1 605 → 302 Ko).
- Hauteur de l'accueil FR : téléphone 6 528 → 4 914 px ; ordinateur 3 517 → 2 985 px. D, E, F en attente des conseillers.

## 2026-11-25 — Chinois : carte du concert du 25 mai 2025
- zh uniquement (SK12) : texte de la Présidente pour la carte 25.05.2025 ; patronage = Commission nationale française pour l'UNESCO (festival), A.H.A. finance ce concert seulement, A.I.E.C. exécute (SK9).

## 2026-11-25 (SK8, vérification des sources)
- Humain : demande de vérifier les informations publiques de chaque partenaire avant toute formulation.
- IA : vérifié le site du Comité d'animation culturelle Paris 1 (programme 2024), les statuts de l'Ordre de Malte France (RUP, décret du 19 août 1928) et les pages publiques du Fleuron Saint-Jean (péniche d'accueil). Carte « Musique » : faits 2024 seulement là où ils sont attestés (14e édition, 24 mai 2024, patronage CNFU) ; retrait de « porté par le Comité » et de « 15e » pour 2025, en attente de confirmation. Collecte d'hiver : Fleuron Saint-Jean, 500 paires de chaussettes, 24 plaids-capes, acheminement organisé par l'A.H.A.
- Humain : confirme 2025 (affiche, source non publiée) : 15e édition, organisée par le Comité, patronage CNFU, Orchestre à cordes de Paris (membres de l'Orchestre national de France), soutien A.H.A., mise en œuvre A.I.E.C. IA : carte « Musique », actualité 2025 et JSON-LD mis à jour dans les six langues.
- Humain : corrige une confusion : le Festival de la diversité culturelle est celui du Comité (nombreux événements, lieux divers, patronage CNFU pour l'ensemble) ; seuls les concerts du 24 mai 2024 et du 25 mai 2025 à l'église Saint-Louis-en-l'Île relèvent de nos actions. IA : carte « Musique », actualité 2025 et JSON-LD (Festival distinct, superEvent) réécrits dans les six langues ; règle SK9 proposée.
- IA (relecture SK0–SK9) : chiffre « 2 concerts » précisé (soutenus au Festival) ; partenaire Comité présenté comme organisateur du Festival ; Ordre de Malte : collecte 2026 ajoutée ; carte « Aînés » : dons aux sans-abri (avec les partenaires) séparés de nos collectes pour maisons de retraite et paroisses ; appel aux bénévoles « avec nos partenaires » ; date des chiffres. Points de gouvernance et partenaires signalés pour vérification humaine.
- Humain : corrige les dons de novembre 2024 : 40 manteaux offerts par une entreprise membre en Chine, acheminés par une entreprise membre en France, remis au curé d'une paroisse du 20e arrondissement (pas à l'Ordre de Malte). Titres de la Présidente d'honneur, noms, accord Paris Pont Alexandre III et chiffres confirmés (justificatifs internes). IA : actualité 25.11.2024 et ligne partenaire Ordre de Malte corrigées dans les six langues.
- Humain : fournit la lettre du Comité du 25 septembre 2024 (source interne, non publiée) : 15e édition du 17 au 27 mai 2025, patronage CNFU, invitation à collaborer. IA : « à l'invitation du Comité » et dates du festival 2025 ajoutées (carte « Musique », actualité 2025, JSON-LD), six langues.
- Humain : précise l'origine de l'A.H.A. (fin 2023, sous l'impulsion des deux Présidents d'honneur ; sa Présidente est membre de La Voix de la Compassion) et que les dons de manteaux 2024 étaient une initiative de La Voix de la Compassion, avec l'aide de l'A.H.A. ; reçus de dons conjoints. IA : Gouvernance, carte « Aînés », actualité 2024, ligne partenaire et JSON-LD mis à jour dans les six langues ; nom chinois officiel 法国国际妙音同善会.
- Humain : les exemples de projets jeunes (cours de chinois, concours humain–IA, « Pont entre les générations ») étaient des illustrations, non des projets confirmés. IA : liste retirée dans les six langues ; l'A.I.E.C. est décrite en une phrase comme « lieu de projets pratiques pour les jeunes ».
- Humain : ajouter que l'A.H.A. a été créée grâce à l'amitié et au soutien de ses deux Présidents d'honneur. IA : repère « 2023 » (numéro RNA laissé au pied de page pour l'équilibre visuel) et Gouvernance mis à jour dans les six langues.
- IA (SK0) : llms.txt complété par les faits vérifiés et les règles de formulation (festival du partenaire / nos concerts, initiative des dons 2024, titres sans noms).
- Humain (conseillers) : page d'accueil trop longue ; mettre en valeur le Président exécutif ; question des cookies. IA : accueil raccourci (−24 % sur ordinateur) avec trois cartes résumées « En savoir plus » ; nouvelles sous-pages actions.html (texte complet, chiffres) et gouvernance.html (Présidents d'honneur + Président exécutif pour la France, d'après la lettre de mandat du 1er juillet 2024 ; publié par son seul titre, à sa demande) dans les six langues ; sitemap, hreflang et llms.txt à jour ; bloc « Amis et partenaires » prêt mais masqué tant qu'aucune liste avec accord écrit n'est fournie ; aucun cookie ajouté.
- Humain : nom du bloc « 友谊花园 / Jardin de l'amitié » ; accord pour une mesure d'audience sans cookie ; refonte de l'accueil à décider après étude comparative. IA : bloc Jardin de l'amitié placé sur l'accueil, masqué tant que FRIENDS est vide (entrées uniquement avec formulaire signé) ; option GoatCounter prête (GOATCOUNTER='' = désactivée), texte de transparence six langues prêt.
- Humain : compte GoatCounter créé (code harmonie-amitie). IA : mesure d'audience sans cookie activée sur toutes les pages (18 pages, 404 et mentions légales) ; phrase de transparence mise à jour dans les six langues et paragraphe « Données personnelles » des mentions légales complété. Aucun bandeau nécessaire.
- Humain : relecture du chinois par un conseiller ; nouveau principe SK12 « 和而不同 » (chaque langue suit ses propres usages et peut évoluer séparément, faits identiques). IA : page chinoise seule retouchée (titre, mission, chiffres, actions, gouvernance, actualités, adhésion, pied de page) ; « 法国马耳他骑士团 » remplace « 马耳他骑士团法国分会 » ; « 募捐 » proposé par le conseiller remplacé par « 物资募集 » (l'A.H.A. ne collecte pas d'argent) ; « 受…委托 » reformulé en « 根据…委托协议 » (sens du mandat à confirmer). Autres langues inchangées.

## 2026-11-25
- Principe de discrétion : actualités et cartes rédigées en donnant le premier rôle aux partenaires (Comité d'animation culturelle Paris 1, Ordre de Malte France, donateurs en Chine, A.I.E.C.) ; personnes désignées par leur titre ; patronage de la CNFU mentionné pour la seule édition 2024 (vérifiée).
- Mission recentrée sur les valeurs communes (paix, amitié, amour) sur conseil des conseillers ; l'IA n'apparaît plus que comme un projet de pratique de l'A.I.E.C. ; titre d'accueil « au fil des générations ».
- Relecture selon les règles SK0–SK6 : données structurées (association, partenaire, concerts), fichier llms.txt pour les agents, ce journal.
- Formulations : plus d'annonce de dons en ligne ni de lettre trimestrielle ni de rapport 2026 non encore disponibles ; « منظمة مالطا » au lieu de « فرسان مالطا » en arabe.
- Rôles A.H.A. (passerelle, sans flux financiers) / A.I.E.C. (projets de pratique pour les jeunes, concerts 2024 et 2025) ; aucune formulation commerciale (vente, rémunération, offre bancaire retirées).

## 2026-11-24
- Mise en ligne du site en six langues (FR, ZH, EN, ES, RU, AR), sceau 和谊 sur la page chinoise uniquement, adhésion gratuite, actualités en cours, partenaires.
