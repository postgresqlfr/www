---
title: "31.2. Évaluation des tests"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Évaluation des tests</span><div class="supported-versions">Supported Versions: <a href="../18/regress-evaluation.html">18</a> / <strong>17</strong> / <a href="../16/regress-evaluation.html">16</a> / <a href="../15/regress-evaluation.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="regress-run.html" title="31.1. Lancer les tests"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 31.1. Lancer les tests</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/regress-evaluation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-variant.html" title="31.3. Fichiers de comparaison de variants">31.3. Fichiers de comparaison de variants <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 31\.2\. Évaluation des tests { id="REGRESS-EVALUATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-MESSAGE-DIFFERENCES">31.2.1. Différences dans les messages d'erreurs</a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-LOCALE-DIFFERENCES">31.2.2. Différences au niveau des locales</a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-DATE-TIME-DIFFERENCES">31.2.3. Différences au niveau des dates/heures</a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-FLOAT-DIFFERENCES">31.2.4. Différences sur les nombres à virgules flottantes</a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-ORDERING-DIFFERENCES">31.2.5. Différences dans l'ordre des lignes</a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-STACK-DEPTH">31.2.6. Profondeur insuffisante de la pile</a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-RANDOM-TEST">31.2.7. Test <span class="quote">« <span class="quote">random</span> »</span></a></span></dt><dt><span class="sect2"><a href="regress-evaluation.html#REGRESS-EVALUATION-CONFIG-PARAMS">31.2.8. Paramètres de configuration</a></span></dt></dl></div><p>
   Quelques installations de <span class="productname">PostgreSQL</span>
   proprement installées et totalement fonctionnelles peuvent
   <span class="quote">« <span class="quote">échouer</span> »</span> sur certains des tests de régression à cause de
   certains points spécifiques à la plateforme comme une représentation de
   nombres à virgules flottantes ou <span class="quote">« <span class="quote">message wording</span> »</span>. Les tests
   sont actuellement évalués en utilisant une simple comparaison
   <code class="command">diff</code> avec les sorties générées sur un système de
   référence, donc les résultats sont sensibles aux petites différences
   système. Quand un test est rapporté comme <span class="quote">« <span class="quote">échoué</span> »</span>, toujours
   examiner les différences entre les résultats attendus et ceux obtenus ;
   vous pourriez très bien trouver que les différences ne sont pas significatives.
   Néanmoins, nous nous battons toujours pour maintenir des fichiers de
   références précis et à jour pour toutes les plateformes supportées de façon à
   ce que tous les tests puissent réussir.
  </p><p>
   Les sorties actuelles des tests de régression sont dans les fichiers du
   répertoire <code class="filename">src/test/regress/results</code>. Le script de test
   utilise <code class="command">diff</code> pour comparer chaque fichier de sortie avec
   les sorties de référence stockées dans le répertoire
   <code class="filename">src/test/regress/expected</code>. Toutes les différences sont
   conservées pour que vous puissiez les regarder dans
   <code class="filename">src/test/regress/regression.diffs</code>. (Lors de l'exécution
   d'une suite de tests en dehors des tests internes, ces fichiers doivent
   apparaître dans le sous-répertoire adéquat, mais pas
   <code class="filename">src/test/regress</code>.)
  </p><p>
   Si vous n'aimez pas
   les options utilisées par défaut pour la commande <code class="command">diff</code>,
   configurez la variable d'environnement <code class="envar">PG_REGRESS_DIFF_OPTS</code>.
   Par exemple <code class="literal">PG_REGRESS_DIFF_OPTS='-c'</code> (ou vous pouvez
   lancer <code class="command">diff</code> vous-même, si vous préférez).
  </p><p>
   Si, pour certaines raisons, une plateforme particulière génère un
   <span class="quote">« <span class="quote">échec</span> »</span> pour un test donné mais qu'une revue de la sortie vous
   convaint que le résultat est valide, vous pouvez ajouter un nouveau fichier
   de comparaison pour annuler le rapport d'échec pour les prochains lancements
   du test. Voir la <a class="xref" href="regress-variant.html" title="31.3. Fichiers de comparaison de variants">Section 31.3</a> pour les détails.
  </p></div>

### 31\.2\.1\. Différences dans les messages d'erreurs { id="REGRESS-EVALUATION-MESSAGE-DIFFERENCES" }

<div class="pgContent"><p>
    Certains des tests de régression impliquent des valeurs en
    entrée intentionnellement invalides. Les messages d'erreur peuvent
    provenir soit du code de <span class="productname">PostgreSQL</span> soit des
    routines système de la plateforme hôte. Dans ce dernier cas, les messages
    pourraient varier entre plateformes mais devraient toujours refléter des
    informations similaires. Ces différences dans les messages résulteront en
    un échec du test de régression qui pourrait être validé après vérification.
   </p></div>

### 31\.2\.2\. Différences au niveau des locales { id="REGRESS-EVALUATION-LOCALE-DIFFERENCES" }

<div class="pgContent"><p>
    Si vous lancez des tests sur un serveur initialisé avec
    une locale autre que C, alors il pourrait y avoir des différences dans les
    ordres de tris. La suite de tests de régression est initialisée pour gérer
    ce problème en fournissant des fichiers de résultats alternatifs qui
    gèrent ensemble un grand nombre de locales.
   </p><p>
    Pour exécuter les tests dans une locale différente lors de l'utilisation
    de la méthode d'installation temporaire, passez les variables d'environnement
    relatives à la locale sur la ligne de commande de
    <code class="command">make</code>, par exemple :
    </p><pre class="programlisting">
make check LANG=de_DE.utf8
    </pre><p>
    (Le pilote de tests des régressions déconfigure <code class="envar">LC_ALL</code>,
    donc choisir la locale par cette variable ne fonctionne pas.) Pour
    ne pas utiliser de locale, vous devez soit déconfigurer toutes les
    variables d'environnement relatives aux locales (ou les configurer à
    <code class="literal">C</code>) ou utiliser une option spéciale :
    </p><pre class="programlisting">
make check NO_LOCALE=1
    </pre><p>
    Lors de l'exécution des tests sur une installation existante, la
    configuration de la locale est déterminée d'après l'installation
    existante. Pour la modifier, initialiser le cluster avec une locale
    différente en passant les options appropriées à <code class="command">initdb</code>.
   </p><p>
    En général, il est conseillé d'essayer l'exécution des tests de régression
    dans la configuration de locale souhaitée pour l'utilisation en production,
    car cela testera aussi les portions de code relatives à l'encodage et à la
    locale qui pourront être utilisées en production. Suivant l'environnement
    du système d'exploitation, vous pourrez obtenir des échecs, mais vous saurez
    au moins le comportement à attendre sur la locale lorsque vous utiliserez
    vos vraies applications.
   </p></div>

### 31\.2\.3\. Différences au niveau des dates/heures { id="REGRESS-EVALUATION-DATE-TIME-DIFFERENCES" }

<div class="pgContent"><p>
    La plupart des résultats date/heure sont dépendants de l'environnement
    de zone horaire. Les fichiers de référence sont générés pour la zone
    horaire <code class="literal">America/Los_Angeles</code>, et il y aura
    des échecs apparents si les tests ne sont pas lancés avec ce paramétrage de
    fuseau horaire. Le pilote des tests de régression initialise la variable
    d'environnement <code class="envar">PGTZ</code> à <code class="literal">America/Los_Angeles</code>
    ce qui nous assure normalement de bons résultats.
   </p></div>

### 31\.2\.4\. Différences sur les nombres à virgules flottantes { id="REGRESS-EVALUATION-FLOAT-DIFFERENCES" }

<div class="pgContent"><p>
    Quelques tests impliquent des calculs sur des nombres flottants à 64 bits
    (<code class="type">double precision</code>) à partir de colonnes de tables. Des
    différences dans les résultats appliquant des fonctions mathématiques à des
    colonnes <code class="type">double precision</code> ont été observées. Les tests de
    <code class="literal">float8</code> et <code class="literal">geometry</code> sont particulièrement sensibles
    aux différences entre plateformes, voire aux différentes options
    d'optimisation des compilateurs. L'œil humain
    est nécessaire pour déterminer la véritable signification de ces différences,
    habituellement situées après la dixième décimale.
   </p><p>
    Certains systèmes affichent moins zéro comme <code class="literal">-0</code> alors que
    d'autres affichent seulement <code class="literal">0</code>.
   </p><p>
    Certains systèmes signalent des erreurs avec <code class="function">pow()</code> et
    <code class="function">exp()</code> différemment suivant le mécanisme attendu du
    code de <span class="productname">PostgreSQL</span>.
   </p></div>

### 31\.2\.5\. Différences dans l'ordre des lignes { id="REGRESS-EVALUATION-ORDERING-DIFFERENCES" }

<div class="pgContent"><p>
    Vous pourriez voir des différences dans lesquelles les mêmes lignes sont
    affichées dans un ordre différent de celui qui apparaît dans le fichier de
    référence. Dans la plupart des cas, ce n'est pas à strictement parlé un
    bogue. La plupart des scripts de tests de régression ne sont pas assez
    stricts pour utiliser un <code class="literal">ORDER BY</code> sur chaque
    <code class="literal">SELECT</code> et, du coup, l'ordre des lignes pourrait ne pas être
    correctement défini suivant la spécification SQL. En pratique, comme nous
    sommes avec les mêmes requêtes sur les mêmes données avec le même logiciel,
    nous obtenons habituellement le même résultat sur toutes les plateformes et
    le manque d'<code class="literal">ORDER BY</code> n'est pas un problème. Quelques requêtes
    affichent des différences d'ordre entre plateformes. Lors de tests avec un
    serveur déjà installé, les différences dans l'ordre des lignes peuvent
    aussi être causées par un paramètrage des locales à une valeur différente
    de C ou par un paramètrage personnalisé, comme des valeurs personnalisées
    de <code class="varname">work_mem</code> ou du coût du planificateur.
   </p><p>
    Du coup, si vous voyez une différence dans l'ordre, vous n'avez pas à vous
    inquiéter sauf si la requête possède un <code class="literal">ORDER BY</code> que votre
    résultat ne respecte pas. Néanmoins, rapportez tout de même ce problème que nous
    ajoutions un <code class="literal">ORDER BY</code> à cette requête pour éliminer les faux
    <span class="quote">« <span class="quote">échecs</span> »</span> dans les versions suivantes.
   </p><p>
    Vous pourriez vous demander pourquoi nous n'ordonnons pas toutes les
    requêtes des tests de régression explicitement pour supprimer ce problème
    une fois pour toutes. La raison est que cela rendrait les tests de
    régression moins utiles car ils tendraient à exercer des types de plans de
    requêtes produisant des résultats ordonnés à l'exclusion de celles qui ne
    le font pas.
   </p></div>

### 31\.2\.6\. Profondeur insuffisante de la pile { id="REGRESS-EVALUATION-STACK-DEPTH" }

<div class="pgContent"><p>
    Si les tests d'<code class="literal">erreurs</code> se terminent avec un arrêt
    brutal du serveur pendant la commande <code class="literal">select
     infinite_recurse()</code>, cela signifie que la limite de la plateforme pour
    la taille de pile du processus est plus petite que le paramètre
    <a class="xref" href="runtime-config-resource.html#GUC-MAX-STACK-DEPTH">max_stack_depth</a>
    ne l'indique. Ceci est corrigeable
    en exécutant le postmaster avec une limite pour la taille de pile plus
    importante (4 Mo est recommandé avec la valeur par défaut de
    <code class="varname">max_stack_depth</code>). Si vous n'êtes pas capables de le faire, une
    alternative est de réduire la valeur de <code class="varname">max_stack_depth</code>.
   </p><p>
    Sur les plateformes supportant <code class="function">getrlimit()</code>, le serveur
    devrait choisir automatiquement une valeur sûre pour
    <code class="varname">max_stack_depth</code> ; donc, à moins de surcharger
    manuellement ce paramètre, un échec de ce type est un bug à reporter.
   </p></div>

### 31\.2\.7\. Test <span class="quote">« <span class="quote">random</span> »</span> { id="REGRESS-EVALUATION-RANDOM-TEST" }

<div class="pgContent"><p>
    Le script de tests <code class="literal">random</code> a pour but de produire
    des résultats aléatoires. Dans de très rares cas, ceci fait échouer random
    aux tests de régression. Saisir :
    </p><pre class="programlisting">diff results/random.out expected/random.out</pre><p>
ne devrait produire au plus que quelques lignes différentes. Cela est normal
     et ne devient préoccupant que si les tests random échouent en permanence
     lors de tests répétés
    </p></div>

### 31\.2\.8\. Paramètres de configuration { id="REGRESS-EVALUATION-CONFIG-PARAMS" }

<div class="pgContent"><p>
     Lors de l'exécution de tests contre une installation existante, certains
     paramètres configurés à des valeurs spécifiques pourraient causer l'échec
     des tests. Par exemple, modifier des paramètres comme
     <code class="varname">enable_seqscan</code> ou <code class="varname">enable_indexscan</code>
     pourrait être la cause de changements de plan affectant le résultat des
     tests qui utilisent <code class="command">EXPLAIN</code>.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="regress-run.html" title="31.1. Lancer les tests"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 31.1. Lancer les tests</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 31. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/regress-evaluation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-variant.html" title="31.3. Fichiers de comparaison de variants">31.3. Fichiers de comparaison de variants <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/regress-evaluation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/regress.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
