<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>73.6. Emplacement des pages de la base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="storage-init.html" title="73.5. Fichier d'initialisation" /><link rel="next" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Emplacement des pages de la base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="storage-init.html" title="73.5. Fichier d'initialisation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="storage.html" title="Chapitre 73. Stockage physique de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="storage-hot.html" title="73.7. Heap-Only Tuples (HOT)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">73.5. Fichier d'initialisation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 73.7. Heap-Only Tuples (<acronym class="acronym">HOT</acronym>)</td></tr></table></div><div class="sect1" id="STORAGE-PAGE-LAYOUT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">73.6. Emplacement des pages de la base de données <a href="#STORAGE-PAGE-LAYOUT" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="storage-page-layout.html#STORAGE-TUPLE-LAYOUT">73.6.1. Disposition d'une ligne de table</a></span></dt></dl></div><p>
   Cette section fournit un aperçu du format des pages utilisées par les tables et
   index de <span class="productname">PostgreSQL</span>.<a href="#ftn.id-1.10.24.8.2.2" class="footnote"><sup class="footnote" id="id-1.10.24.8.2.2">[17]</sup></a>
   Les séquences et les tables <acronym class="acronym">TOAST</acronym> sont formatées comme des
   tables standards.
  </p><p>
   Dans l'explication qui suit, un <em class="firstterm">octet</em> contient huit
   bits. De plus, le terme <em class="firstterm">élément</em> fait référence à une
   valeur de données individuelle qui est stockée dans une page. Dans une table,
   un élément est une ligne ; dans un index, un élément est une entrée
   d'index.
  </p><p>
   Chaque table et index est stocké comme un tableau de <em class="firstterm">pages</em> d'une
   taille fixe (habituellement 8 ko, bien qu'une taille de page différente
   peut être sélectionnée lors de la compilation du serveur). Dans une table,
   toutes les pages sont logiquement équivalentes pour qu'un élément (ligne)
   particulier puisse être stocké dans n'importe quelle page. Dans les index, la
   première page est généralement réservée comme <em class="firstterm">métapage</em> contenant
   des informations de contrôle, et il peut exister différents types de pages à
   l'intérieur de l'index, suivant la méthode d'accès à l'index. Les tables ont
   aussi une carte de visibilité dans un fichier de suffixe <code class="literal">_vm</code>,
   pour tracer les pages dont on sait qu'elles ne contiennent pas de lignes mortes
   et qui n'ont pas du coup besoin de VACUUM.
  </p><p>
   <a class="xref" href="storage-page-layout.html#PAGE-TABLE" title="Tableau 73.2. Disposition générale d'une page">Tableau 73.2</a> affiche le contenu complet d'une page. Il existe
   cinq parties pour chaque page.
  </p><div class="table" id="PAGE-TABLE"><p class="title"><strong>Tableau 73.2. Disposition générale d'une page</strong></p><div class="table-contents"><table class="table" summary="Disposition générale d'une page" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Élément</th><th>Description</th></tr></thead><tbody><tr><td>PageHeaderData</td><td>Longueur de 24 octets. Contient des informations générales sur la page y compris
       des pointeurs sur les espaces libres.</td></tr><tr><td>ItemIdData</td><td>Tableau d'identifiants d'élément pointant vers les éléments réels.
       Chaque enregistrement est une paire (décalage, longueur). 4 octets par
       élément.</td></tr><tr><td>Free space</td><td>L'espace non alloué. Les pointeurs de nouveaux éléments sont alloués
       à partir du début de cette région, les nouveaux éléments à partir de la
       fin.</td></tr><tr><td>Items</td><td>Les éléments eux-mêmes.</td></tr><tr><td>Special space</td><td>Données spécifiques des méthodes d'accès aux index. Différentes
       méthodes stockent différentes données. Vide pour les tables
       ordinaires.</td></tr></tbody></table></div></div><br class="table-break" /><p>

   Les 24 premiers octets de chaque page consistent en un en-tête de page
   (<code class="structname">PageHeaderData</code>). Son format est détaillé dans
   <a class="xref" href="storage-page-layout.html#PAGEHEADERDATA-TABLE" title="Tableau 73.3. Disposition de PageHeaderData">Tableau 73.3</a>. Le premier champ trace l'entrée la
   plus récente dans les journaux de transactions pour cette page. Le deuxième
   champ contient la somme de contrôle de la page si <a class="xref" href="app-initdb.html#APP-INITDB-DATA-CHECKSUMS">data checksums</a> est activé. Ensuite se trouve un champ
   sur deux octets contenant des drapeaux. Il est suivi de champs entiers sur
   deux octets (<code class="structfield">pd_lower</code>,
   <code class="structfield">pd_upper</code> et
   <code class="structfield">pd_special</code>). Ils contiennent les décalages en
   octets du début de page vers le début de l'espace non alloué, vers la fin de
   l'espace non alloué et vers le début de l'espace spécial. Les deux octets
   suivants de l'en-tête de page,
   <code class="structfield">pd_pagesize_version</code>, enregistrent la taille de la
   page et un indicateur de version. À partir de la version 8.3 de
   <span class="productname">PostgreSQL</span>, le numéro de version est 4 ;
   <span class="productname">PostgreSQL</span> 8.1 et 8.2 ont utilisé le numéro de version 3 ;
   <span class="productname">PostgreSQL</span> 8.0 a utilisé le numéro de version 2 ;
   <span class="productname">PostgreSQL</span> 7.3 et 7.4 ont utilisé le numéro de
   version 1 ; les versions précédentes utilisaient le numéro de version 0.
   (La disposition fondamentale de la page et le format de l'en-tête n'ont pas changé
   dans la plupart de ces versions mais la disposition de l'en-tête des lignes de tête a
   changé.) La taille de la page est seulement présente comme vérification
   croisée ; il n'existe pas de support pour avoir plus d'une taille de
   page dans une installation.
   Le dernier champ est une aide indiquant si traiter la page serait
   profitable : il garde l'information sur le plus vieux XMAX non traité
   de la page.
  </p><div class="table" id="PAGEHEADERDATA-TABLE"><p class="title"><strong>Tableau 73.3. Disposition de PageHeaderData</strong></p><div class="table-contents"><table class="table" summary="Disposition de PageHeaderData" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Champ</th><th>Type</th><th>Longueur</th><th>Description</th></tr></thead><tbody><tr><td>pd_lsn</td><td>PageXLogRecPtr</td><td>8 octets</td><td>LSN : octet suivant le dernier octet de l'enregistrement
       WAL pour la dernière modification de cette page</td></tr><tr><td>pd_checksum</td><td>uint16</td><td>2 octets</td><td>Somme de contrôle de la page</td></tr><tr><td>pd_flags</td><td>uint16</td><td>2 octets</td><td>Bits d'état</td></tr><tr><td>pd_lower</td><td>LocationIndex</td><td>2 octets</td><td>Décalage jusqu'au début de l'espace libre</td></tr><tr><td>pd_upper</td><td>LocationIndex</td><td>2 octets</td><td>Décalage jusqu'à la fin de l'espace libre</td></tr><tr><td>pd_special</td><td>LocationIndex</td><td>2 octets</td><td>Décalage jusqu'au début de l'espace spécial</td></tr><tr><td>pd_pagesize_version</td><td>uint16</td><td>2 octets</td><td>Taille de la page et disposition de l'information du numéro de
       version</td></tr><tr><td>pd_prune_xid</td><td>TransactionId</td><td>4 bytes</td><td>Plus vieux XMAX non traité sur la page, ou zéro si aucun</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Tous les détails se trouvent dans
   <code class="filename">src/include/storage/bufpage.h</code>.
  </p><p>

   Après l'en-tête de la page se trouvent les identificateurs d'élément
   (<code class="type">ItemIdData</code>), chacun nécessitant quatre octets. Un identificateur
   d'élément contient un décalage d'octet vers le début d'un élément, sa
   longueur en octets, et quelques bits d'attributs qui affectent son
   interprétation. Les nouveaux identificateurs d'éléments sont alloués si
   nécessaire à partir du début de l'espace non alloué. Le nombre d'identificateurs
   d'éléments présents peut être déterminé en regardant
   <code class="structfield">pd_lower</code>, qui est augmenté pour allouer un nouvel
   identificateur. Comme un identificateur d'élément n'est jamais déplacé tant qu'il
   n'est pas libéré, son index pourrait être utilisé sur une base à long terme
   pour référencer un élément, même quand l'élément lui-même est déplacé le long de
   la page pour compresser l'espace libre. En fait, chaque pointeur vers un
   élément (<code class="type">ItemPointer</code>, aussi connu sous le nom de
   <code class="type">CTID</code>), créé par <span class="productname">PostgreSQL</span> consiste
   en un numéro de page et l'index de l'identificateur d'élément.

  </p><p>

   Les éléments eux-mêmes sont stockés dans l'espace alloué en marche arrière,
   à partir de la fin de l'espace non alloué. La structure exacte varie
   suivant le contenu de la table. Les tables et les séquences utilisent toutes
   les deux une structure nommée <code class="type">HeapTupleHeaderData</code>, décrite
   ci-dessous.

  </p><p>

   La section finale est la <span class="quote">« <span class="quote">section spéciale</span> »</span> qui pourrait
   contenir tout ce que les méthodes d'accès souhaitent stocker. Par exemple,
   les index b-tree stockent des liens vers les enfants gauche et droit de la
   page ainsi que quelques autres données sur la structure de l'index. Les
   tables ordinaires n'utilisent pas du tout de section spéciale (indiquée
   en configurant <code class="structfield">pd_special</code> à la taille de la page).

  </p><p>
   <a class="xref" href="storage-page-layout.html#STORAGE-PAGE-LAYOUT-FIGURE" title="Figure 73.1. Disposition d'une page">Figure 73.1</a> illustre comment ces parties
   sont placées dans un bloc.
  </p><div class="figure" id="STORAGE-PAGE-LAYOUT-FIGURE"><p class="title"><strong>Figure 73.1. Disposition d'une page</strong></p><div class="figure-contents"><div class="mediaobject"><object type="image/svg+xml" data="pagelayout.svg" width="100%"></object></div></div></div><br class="figure-break" /><div class="sect2" id="STORAGE-TUPLE-LAYOUT"><div class="titlepage"><div><div><h3 class="title">73.6.1. Disposition d'une ligne de table <a href="#STORAGE-TUPLE-LAYOUT" class="id_link">#</a></h3></div></div></div><p>
    Toutes les lignes de la table sont structurées de la même façon. Il existe
    un en-tête à taille fixe (occupant 23 octets sur la plupart des machines),
    suivi par un bitmap NULL optionnel, un champ ID de l'objet optionnel et les
    données de l'utilisateur. L'en-tête est détaillé dans <a class="xref" href="storage-page-layout.html#HEAPTUPLEHEADERDATA-TABLE" title="Tableau 73.4. Disposition de HeapTupleHeaderData">Tableau 73.4</a>. Les données réelles de l'utilisateur
    (les colonnes de la ligne) commencent au décalage indiqué par
    <code class="structfield">t_hoff</code>, qui doit toujours être un multiple de la distance
    MAXALIGN pour la plateforme. Le bitmap NULL est seulement présent si le bit
    <em class="firstterm">HEAP_HASNULL</em> est initialisé dans
    <code class="structfield">t_infomask</code>. S'il est présent, il commence juste
    après l'en-tête fixe et occupe suffisamment d'octets pour avoir un bit par colonne
    de données (c'est-à-dire le nombre de bits identique au nombre d'attributs dans
    <code class="structfield">t_infomask2</code>). Dans cette
    liste de bits, un bit 1 indique une valeur non NULL, un bit 0 une valeur
    NULL. Quand le bitmap n'est pas présent, toutes les colonnes sont supposées
    non NULL. L'ID de l'objet est seulement présent si le bit
    <em class="firstterm">HEAP_HASOID_OLD</em> est initialisé dans
    <code class="structfield">t_infomask</code>. S'il est présent, il apparaît juste
    avant la limite <code class="structfield">t_hoff</code>. Tout ajout nécessaire pour faire
    de <code class="structfield">t_hoff</code> un multiple de MAXALIGN apparaîtra entre le
    bitmap NULL et l'ID de l'objet. (Ceci nous assure en retour que l'ID de
    l'objet est convenablement aligné.)

   </p><div class="table" id="HEAPTUPLEHEADERDATA-TABLE"><p class="title"><strong>Tableau 73.4. Disposition de HeapTupleHeaderData</strong></p><div class="table-contents"><table class="table" summary="Disposition de HeapTupleHeaderData" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Champ</th><th>Type</th><th>Longueur</th><th>Description</th></tr></thead><tbody><tr><td>t_xmin</td><td>TransactionId</td><td>4 octets</td><td>XID d'insertion</td></tr><tr><td>t_xmax</td><td>TransactionId</td><td>4 octets</td><td>XID de suppression</td></tr><tr><td>t_cid</td><td>CommandId</td><td>4 octets</td><td>CID d'insertion et de suppression (surcharge avec t_xvac)</td></tr><tr><td>t_xvac</td><td>TransactionId</td><td>4 octets</td><td>XID pour l'opération VACUUM déplaçant une version de ligne</td></tr><tr><td>t_ctid</td><td>ItemPointerData</td><td>6 octets</td><td>TID en cours pour cette version de ligne ou pour une version plus
        récente</td></tr><tr><td>t_infomask2</td><td>uint16</td><td>2 octets</td><td>nombre d'attributs et quelques bits d'état</td></tr><tr><td>t_infomask</td><td>uint16</td><td>2 octets</td><td>différents bits d'options (flag bits)</td></tr><tr><td>t_hoff</td><td>uint8</td><td>1 octet</td><td>décalage vers les données utilisateur</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Tous les détails sont disponibles dans
    <code class="filename">src/include/access/htup_details.h</code>.
   </p><p>

    Interpréter les données réelles peut seulement se faire avec des informations
    obtenues à partir d'autres tables, principalement
    <code class="structname">pg_attribute</code>. Les valeurs clés nécessaires pour
    identifier les emplacements des champs sont
    <code class="structfield">attlen</code> et <code class="structfield">attalign</code>.
    Il n'existe aucun moyen pour obtenir directement un attribut particulier,
    sauf quand il n'y a que des champs de largeur fixe et aucune colonne NULL.
    Tout ceci est emballé dans les fonctions
    <em class="firstterm">heap_getattr</em>, <em class="firstterm">fastgetattr</em>
    et <em class="firstterm">heap_getsysattr</em>.
   </p><p>

    Pour lire les données, vous avez besoin d'examinez chaque attribut à son
    tour. Commencez par vérifier si le champ est NULL en fonction du bitmap NULL.
    S'il l'est, allez au suivant. Puis, assurez-vous que vous avez le bon
    alignement. Si le champ est un champ à taille fixe, alors tous les octets
    sont placés simplement. S'il s'agit d'un champ à taille variable
    (attlen = -1), alors c'est un peu plus compliqué. Tous les types de données
    à longueur variable partagent la même structure commune d'en-tête,
    <code class="type">struct varlena</code>, qui inclut la longueur totale de la valeur stockée
    et quelques bits d'option. Suivant les options, les données pourraient être
    soit dans la table de base soit dans une table <acronym class="acronym">TOAST</acronym> ;
    elles pourraient aussi être compressées (voir <a class="xref" href="storage-toast.html" title="73.2. TOAST">Section 73.2</a>).

   </p></div><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.10.24.8.2.2" class="footnote"><p><a href="#id-1.10.24.8.2.2" class="para"><sup class="para">[17] </sup></a>
     Actuellement, l'utilisation de ce format de page n'est pas requis, que ce
     soit pour les méthodes d'accès aux tables comme aux index. La méthode
     d'accès aux tables <code class="literal">heap</code> utilise toujours ce format.
     Toutes les méthodes existantes d'accès aux index utilisent le format
     basique mais les données conservées dans les pages de métadonnées ne
     suivent généralement pas les règles de placement des éléments.
    </p></div></div></div></div></body></html>