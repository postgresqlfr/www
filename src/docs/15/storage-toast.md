---
title: "73.2. TOAST"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">TOAST</span><div class="supported-versions">Supported Versions: <a href="../18/storage-toast.html">18</a> / <a href="../17/storage-toast.html">17</a> / <a href="../16/storage-toast.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="storage-file-layout.html" title="73.1. Emplacement des fichiers de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 73.1. Emplacement des fichiers de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="storage.html" title="Chapitre 73. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/storage-toast.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="storage-fsm.html" title="73.3. Carte des espaces libres">73.3. Carte des espaces libres <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 73\.2\. TOAST { id="STORAGE-TOAST" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="storage-toast.html#STORAGE-TOAST-ONDISK">73.2.1. Stockage TOAST sur disque</a></span></dt><dt><span class="sect2"><a href="storage-toast.html#STORAGE-TOAST-INMEMORY">73.2.2. Stockage TOAST en mémoire, hors-ligne</a></span></dt></dl></div><a id="id-1.10.24.4.2" class="indexterm"></a><a id="id-1.10.24.4.3" class="indexterm"></a><p>
   Cette section fournit un aperçu de <acronym class="acronym">TOAST</acronym> (<span class="foreignphrase"><em class="foreignphrase">The
    Oversized-Attribute Storage Technique</em></span>, la technique de
   stockage des attributs trop grands).
  </p><p>
   Puisque <span class="productname">PostgreSQL</span> utilise une taille de page fixe
   (habituellement 8 ko) et n'autorise pas qu'une ligne s'étende sur plusieurs
   pages. Du coup, il n'est pas possible de stocker de grandes valeurs directement
   dans les champs. Pour dépasser cette limitation, les valeurs de champ
   volumineuses sont compressées et/ou divisées en plusieurs lignes physiques. Ceci
   survient de façon transparente pour l'utilisateur, avec seulement un petit
   impact sur le code du serveur. Cette technique est connue sous l'acronyme
   affectueux de <acronym class="acronym">TOAST</acronym> (ou <span class="quote">« <span class="quote">the best thing since sliced
    bread</span> »</span>). L'infrastructure <acronym class="acronym">TOAST</acronym> est aussi utilisé pour
   améliorer la gestion des valeurs de grande taille en mémoire.
  </p><p>
   Seuls certains types de données supportent <acronym class="acronym">TOAST</acronym>  -- 
   il n'est pas nécessaire d'imposer cette surcharge sur les types de données
   qui ne produisent pas de gros volumes. Pour supporter
   <acronym class="acronym">TOAST</acronym>, un type de données doit avoir une représentation
   (<em class="firstterm">varlena</em>) à longueur variable, dans laquelle,
   généralement, le premier mot de quatre octets contient la longueur totale
   de la valeur en octets (en incluant ce mot). <acronym class="acronym">TOAST</acronym> ne
   restreint pas le reste de la représentation de la donnée. Les
   représentations spéciales appelées collectivement <em class="firstterm">valeurs
    <acronym class="acronym">TOAST</acronym>ées</em> fonctionnent en modifiant et en
   ré-interprétant ce mot de longueur initial. De ce fait, les fonctions C
   supportant un type de données <acronym class="acronym">TOAST</acronym>-able doivent faire
   attention à la façon dont elles gèrent les valeurs en entrées
   potentiellement <acronym class="acronym">TOAST</acronym>ées : une entrée pourrait ne
   pas consister en un mot longueur de quatre octets et son contenu situé
   après tant qu'elle n'a pas été <em class="firstterm">dé-toastée</em>. (Ceci se
   fait habituellement en appelant <code class="function">PG_DETOAST_DATUM</code> avant
   toute action sur une valeur en entrée, mais dans certains cas, des
   approches plus efficaces sont possibles. Voir <a class="xref" href="xtypes.html#XTYPES-TOAST" title="38.13.1. Considérations sur les TOAST">Section 38.13.1</a> pour plus de détails.)
  </p><p>
   <acronym class="acronym">TOAST</acronym> récupère deux bits du mot contenant la longueur
   d'un varlena (ceux de poids fort sur les machines big-endian, ceux de poids
   faible sur les machines little endian), limitant du coup la taille logique
   de toute valeur d'un type de données <acronym class="acronym">TOAST</acronym> à 1 Go
   (2<sup>30</sup> - 1 octets). Quand les deux bits sont à
   zéro, la valeur est une valeur non <acronym class="acronym">TOAST</acronym>é du type de
   données et les bits restants dans le mot contenant la longueur indiquent la
   taille totale du datum (incluant ce mot) en octets. Quand le bit de poids
   fort (ou de poids faible) est à un, la valeur a un en-tête de seulement un
   octet alors qu'un en-tête normal en fait quatre. Les bits restants donnent
   la taille totale du datum (incluant ce mot) en octets. Cette alternative
   supporte un stockage efficace en espace de valeurs plus petites que 127
   octets, tout en permettant au type de données de grossir jusqu'à 1 Go si
   besoin. Les valeurs avec un en-tête sur un octet ne sont pas alignées par
   rapport à une limite particulière, alors que les valeurs avec des en-têtes
   à quatre octets sont au moins alignées sur une limite de quatre
   octets ; la suppression de cet alignement permet de gagner encore un
   peu d'espace supplémentaire qui est significatif quand on le compare au
   stockage d'une petite valeur. Voici un cas particulier. Si les bits
   restants d'un en-tête sur un octet sont tous à zéro (ce qui serait
   impossible pour une longueur auto-inclue), la valeur est un pointeur vers
   la donnée sur disque, avec d'autres alternatives décrites ci-dessous. Le
   type et la taille d'un tel <em class="firstterm">pointeur TOAST</em> sont
   déterminés par le code enregistré dans le deuxième octet du datum. Enfin,
   quand le premier ou dernier bit vaut 0 mais que le bit adjacent vaut 1, le
   contenu du datum a été compressé et doit être décompressé avant de pouvoir
   être utilisé. Dans ce cas, les bits restants du mot longueur de quatre
   octets donnent une taille totale du datum compressé, pas celles des données
   au départ. Notez que la compression est aussi possible pour les données de
   la table TOAST mais l'en-tête varlena n'indique pas si c'est le cas
    --  le contenu du pointeur <acronym class="acronym">TOAST</acronym> le précise.
  </p><p>
   La technique de compression utilisée soit pour les données en ligne ou hors
   ligne est sélectionnable pour chaque colonne en configurant l'option de
   colonne <code class="literal">COMPRESSION</code> avec les commandes <code class="command">CREATE
   TABLE</code> et <code class="command">ALTER TABLE</code>. La valeur par défaut
   pour les colonnes sans paramétrage spécifique correspond à la valeur du
   paramètre <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TOAST-COMPRESSION">default_toast_compression</a> au moment où la
   donnée est insérée.
  </p><p>
   Comme mentionné, il existe plusieurs types de pointeurs
   <acronym class="acronym">TOAST</acronym>. Le type le plus ancien et le plus commun est un
   pointeur vers des données disques stockées dans une <em class="firstterm">table
    <acronym class="acronym">TOAST</acronym></em> qui est séparée, bien qu'associée, de
   la table contenant le pointeur <acronym class="acronym">TOAST</acronym>. Ces pointeurs
   <em class="firstterm">sur disque</em> sont créés par le code de gestion des
   <acronym class="acronym">TOAST</acronym> (dans
   <code class="filename">access/common/toast_internals.c</code>) quand un enregistrement à
   stocker sur disque est trop gros pour être stocké comme d'habitude. Plus de
   détails sont disponibles dans <a class="xref" href="storage-toast.html#STORAGE-TOAST-ONDISK" title="73.2.1. Stockage TOAST sur disque">Section 73.2.1</a>.
   Alternativement, un pointeur <acronym class="acronym">TOAST</acronym> peut contenir un
   pointeur vers des données hors-ligne qui apparaissent ailleurs en mémoire.
   De tels datums ont une vie courte, et n'iront jamais sur disque. Elles sont
   cependant utiles pour éviter de copier et de traiter plusieurs fois de
   grosses données. <a class="xref" href="storage-toast.html#STORAGE-TOAST-INMEMORY" title="73.2.2. Stockage TOAST en mémoire, hors-ligne">Section 73.2.2</a> fournit plus de
   détails.
  </p></div>

### 73\.2\.1\. Stockage TOAST sur disque { id="STORAGE-TOAST-ONDISK" }

<div class="pgContent"><p>
    Si une des colonnes d'une table est <acronym class="acronym">TOAST</acronym>-able, la table
    aura une table <acronym class="acronym">TOAST</acronym> associée, dont l'OID est enregistré
    dans la colonne
    <code class="structname">pg_class</code>.<code class="structfield">reltoastrelid</code>
    pour cette table. Les valeurs <acronym class="acronym">TOAST</acronym>ées sur disque sont
    conservées dans la table <acronym class="acronym">TOAST</acronym>, comme décrit en détails
    ci-dessous.
   </p><p>
    Les valeurs hors-ligne sont divisées (après compression si nécessaire) en
    morceaux d'au plus <code class="literal">TOAST_MAX_CHUNK_SIZE</code> octets
    (par défaut, cette valeur est choisie pour que quatre morceaux de ligne
    tiennent sur une page, d'où les 2000 octets). Chaque morceau est stocké
    comme une ligne séparée dans la table <acronym class="acronym">TOAST</acronym> de la
    table propriétaire. Chaque table <acronym class="acronym">TOAST</acronym> contient les
    colonnes <code class="structfield">chunk_id</code> (un OID identifiant la
    valeur <acronym class="acronym">TOAST</acronym>ée particulière),
    <code class="structfield">chunk_seq</code> (un numéro de séquence pour le
    morceau de la valeur) et <code class="structfield">chunk_data</code> (la donnée
    réelle du morceau). Un index unique sur
    <code class="structfield">chunk_id</code> et
    <code class="structfield">chunk_seq</code> offre une récupération rapide des
    valeurs. Un pointeur datum représentant une valeur
    <acronym class="acronym">TOAST</acronym>ée hors-ligne a par conséquent besoin de stocker
    l'OID de la table <acronym class="acronym">TOAST</acronym> dans laquelle chercher et
    l'OID de la valeur spécifique (son <code class="structfield">chunk_id</code>).
    Par commodité, les pointeurs datums stockent aussi la taille logique du
    datum (taille de la donnée originale non compressée), la taille stockée
    réelle (différente si la compression a été appliquée), et la méthode de
    compression utilisée, si nécessaire. À partir des octets d'en-tête
    varlena, la taille totale d'un pointeur datum <acronym class="acronym">TOAST</acronym>
    est par conséquent de 18 octets quelle que soit la taille réelle de la
    valeur représentée.
   </p><p>
    Le code <acronym class="acronym">TOAST</acronym> est déclenché seulement quand une valeur de ligne
    à stocker dans une table est plus grande que <code class="symbol">TOAST_TUPLE_THRESHOLD</code> octets (habituellement
    2 ko). Le code <acronym class="acronym">TOAST</acronym> compressera et/ou déplacera les valeurs
    de champ hors la ligne jusqu'à ce que la valeur de la ligne soit plus petite que
    <code class="symbol">TOAST_TUPLE_TARGET</code> octets  (habituellement là-aussi
    2 ko) ou que plus aucun gain ne puisse être réalisé.
    Lors d'une opération UPDATE, les valeurs des champs non modifiées sont habituellement
    préservées telles quelles ; donc un UPDATE sur une ligne avec des valeurs hors
    ligne n'induit pas de coûts à cause de <acronym class="acronym">TOAST</acronym> si aucune des valeurs
    hors-ligne n'est modifiée.
   </p><p>
    Le code <acronym class="acronym">TOAST</acronym> connaît quatre stratégies différentes pour stocker
    les colonnes <acronym class="acronym">TOAST</acronym>-ables :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       <code class="literal">PLAIN</code> empêche soit la compression soit le stockage
       hors-ligne. Ceci est la seule stratégie possible
       pour les colonnes des types de données non
       <acronym class="acronym">TOAST</acronym>-ables.
      </p></li><li class="listitem"><p>
       <code class="literal">EXTENDED</code> permet à la fois la compression et le
       stockage hors-ligne. Ceci est la valeur par défaut de la plupart des
       types de données <acronym class="acronym">TOAST</acronym>-ables. La compression sera tentée en
       premier, ensuite le stockage hors-ligne si la ligne est toujours trop
       grande.
      </p></li><li class="listitem"><p>
       <code class="literal">EXTERNAL</code> autorise le stockage hors-ligne mais pas la
       compression. L'utilisation d'<code class="literal">EXTERNAL</code> rendra plus rapides les
       opérations sur des sous-chaînes d'importantes colonnes de type
       <code class="type">text</code> et <code class="type">bytea</code> (au dépens d'un
       espace de stockage accrus) car ces opérations sont optimisées pour
       récupérer seulement les parties requises de la valeur hors-ligne
       lorsqu'elle n'est pas compressée.
      </p></li><li class="listitem"><p>
       <code class="literal">MAIN</code> autorise la compression mais pas le stockage
       hors-ligne. (En réalité le stockage hors-ligne sera toujours réalisé
       pour de telles colonnes mais seulement en dernier ressort s'il n'existe
       aucune autre solution pour diminuer suffisamment la taille de la ligne
       pour qu'elle tienne sur une page.)
      </p></li></ul></div><p>

    Chaque type de données <acronym class="acronym">TOAST</acronym>-able spécifie une stratégie par défaut
    pour les colonnes de ce type de donnée, mais la stratégie pour une colonne d'une table
    donnée peut être modifiée avec <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
      TABLE ... SET STORAGE</code></a>.
   </p><p>
    <code class="symbol">TOAST_TUPLE_TARGET</code> peut être ajusté pour chaque table en
    utilisant <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE ... SET
      (toast_tuple_target = N)</code></a>
   </p><p>
    Cette combinaison a de nombreux avantages comparés à une approche plus directe
    comme autoriser le stockage des valeurs de lignes sur plusieurs pages. En
    supposant que les requêtes sont habituellement qualifiées par comparaison avec
    des valeurs de clé relativement petites, la grosse partie du travail de
    l'exécuteur sera réalisée en utilisant l'entrée principale de la ligne. Les
    grandes valeurs des attributs <acronym class="acronym">TOAST</acronym>és seront seulement récupérées
    (si elles sont sélectionnées) au moment où l'ensemble de résultats est
    envoyé au client. Ainsi, la table principale est bien plus petite
    et un plus grand nombre de ses lignes tiennent dans le cache du tampon partagé,
    ce qui ne serait pas le cas sans aucun stockage hors-ligne.
    Le tri l'utilise aussi, et les tris seront plus souvent réalisés entièrement
    en mémoire. Un petit test a montré qu'une table contenant des pages HTML
    typiques ainsi que leurs URL étaient stockées en à peu près la moitié de la
    taille des données brutes en incluant la table <acronym class="acronym">TOAST</acronym> et que la
    table principale contenait moins de 10 % de la totalité des données (les
    URL et quelques petites pages HTML). Il n'y avait pas de différence à l'exécution
    en comparaison avec une table non <acronym class="acronym">TOAST</acronym>ée, dans laquelle toutes les
    pages HTLM avaient été coupées à 7 ko pour tenir.
   </p></div>

### 73\.2\.2\. Stockage TOAST en mémoire, hors\-ligne { id="STORAGE-TOAST-INMEMORY" }

<div class="pgContent"><p>
    Les pointeurs <acronym class="acronym">TOAST</acronym> peuvent pointer vers des données
    qui ne sont pas sur disque, mais ailleurs, dans la mémoire du processus
    serveur en cours d'exécution. De toute évidence, de tels pointeurs ont
    une durée de vie courte, mais ils n'en restent pas moins utiles. Il
    existe actuellement deux cas : les pointeurs vers des données
    <em class="firstterm">indirectes</em> et les pointeurs vers des données
    <em class="firstterm">étendues</em>.
   </p><p>
    Les pointeurs <acronym class="acronym">TOAST</acronym> indirectes pointent simplement vers
    une valeur varlena dite <span class="foreignphrase"><em class="foreignphrase">non-indirect</em></span> en
    mémoire. Ce cas a été créé à la base comme un PoC (<span class="foreignphrase"><em class="foreignphrase">Proof of
     Concept</em></span>), mais il est actuellement utilisé lors du
    décodage logique pour éviter d'avoir potentiellement à créer des
    enregistrements physiques dépassant 1 Go (ce que le déplacement des
    valeurs hors-ligne du champ dans l'enregistrement pourrait faire).
    L'intérêt est limité car le création du datum pointeur est totalement
    responsable de la survie de la donnée référencée tant que le pointeur
    existe, et aucune infrastructure n'a été mise en place pour aider à ça.
   </p><p>
    Les pointeurs <acronym class="acronym">TOAST</acronym> étendus sont utiles pour les types
    de données complexes dont la représentation sur disque n'est pas
    particulièrement adaptée pour un traitement. Par exemple, la représentation
    varlena standard d'un tableau <span class="productname">PostgreSQL</span> inclut
    des informations sur les dimensions, un champ de bits pour les éléments
    NULL s'il y en a, et enfin les valeurs de tous les éléments dans l'ordre.
    Quand l'élément est lui-même de longueur variable, la seule façon de
    trouver l'élément <em class="replaceable"><code>N</code></em> est de parcourir tous les
    éléments précédents. Cette représentation est appropriée pour le stockage
    sur disque car elle prend peu de place mais pour le traitement du tableau,
    il est mieux d'avoir une représentation <span class="quote">« <span class="quote">étendue</span> »</span> ou
    <span class="quote">« <span class="quote">déconstruite</span> »</span> pour laquelle l'emplacement de chaque élément
    est identifié. Le mécanisme du pointeur <acronym class="acronym">TOAST</acronym> supporte
    ce besoin en autorisant un Datum passé par référencer à pointer vers soit
    une valeur varlena standard (la représentation sur disque) soit un pointeur
    <acronym class="acronym">TOAST</acronym> vers une représentation étendue quelque part en
    mémoire. Les détails de cette représentation étendue sont à la discrétion
    du type de données, bien qu'elle doive avoir un en-tête standard et
    accepter les autres prérequis de l'API indiqués dans
    <code class="filename">src/include/utils/expandeddatum.h</code>. Les fonctions C
    travaillant avec le type de données doivent choisir de gérer une ou l'autre
    représentation. Les fonctions qui ne connaissant pas la représentation
    étendue, et qui de ce fait appliquent <code class="function">PG_DETOAST_DATUM</code>
    à leurs données en entrée, recevront automatiquement la représentation
    varlena traditionnelle. De ce fait, le support d'une représentation étendue
    peut se faire petit à petit, une fonction à la fois.
   </p><p>
    Les pointeurs <acronym class="acronym">TOAST</acronym> vers des valeurs étendues sont
    encore divisés en pointeurs <em class="firstterm">read-write</em>
    (lecture/écriture) et <em class="firstterm">read-only</em> (lecture seule). La
    représentation pointée est la même dans les deux cas, mais une fonction
    qui reçoit un pointeur read-write est autorisée à modifier directement la
    valeur référencée alors qu'une fonction qui reçoit un pointeur read-only
    ne l'est pas ; elle doit tout d'abord créer une copie si elle veut
    avoir une version modifiée de la valeur. Cette distinction et certaines
    conventions associées rendent possible d'éviter des copies inutiles de
    valeurs étendues pendant l'exécution de la requête.
   </p><p>
    Pour tous les types de pointeurs <acronym class="acronym">TOAST</acronym> en mémoire, le
    code de gestion des <acronym class="acronym">TOAST</acronym> s'assurer qu'aucun datum
    pointeur ne puisse être enregistré par erreur sur disque. Les pointeurs
    <acronym class="acronym">TOAST</acronym> en mémoire sont automatiquement étendus en des
    valeurs varlena en ligne tout à fait standards avant leur enregistrement
     --  puis potentiellement convertis en pointeurs
    <acronym class="acronym">TOAST</acronym> sur disque si l'enregistrement devient trop gros.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="storage-file-layout.html" title="73.1. Emplacement des fichiers de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 73.1. Emplacement des fichiers de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="storage.html" title="Chapitre 73. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/storage-toast.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="storage-fsm.html" title="73.3. Carte des espaces libres">73.3. Carte des espaces libres <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/storage-toast.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/storage.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
