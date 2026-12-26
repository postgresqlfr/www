<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>B.4. Fichiers de configuration date/heure</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure" /><link rel="next" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Fichiers de configuration date/heure</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datetime-keywords.html" title="B.3. Mots-clés Date/Heure">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datetime-appendix.html" title="Annexe B. Support de date/heure">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datetime-posix-timezone-specs.html" title="B.5. Spécification POSIX des fuseaux horaires">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">B.3. Mots-clés Date/Heure </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> B.5. Spécification <acronym class="acronym">POSIX</acronym> des fuseaux horaires</td></tr></table></div><div class="sect1" id="DATETIME-CONFIG-FILES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">B.4. Fichiers de configuration date/heure <a href="#DATETIME-CONFIG-FILES" class="id_link">#</a></h2></div></div></div><a id="id-1.11.3.7.2" class="indexterm"></a><p>
   Comme il n'existe pas de réel standard des abréviations de fuseaux
   horaire, <span class="productname">PostgreSQL</span> permet de personnaliser
   l'ensemble des abréviations acceptées par le serveur. Le paramètre
   d'exécution <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE-ABBREVIATIONS">timezone_abbreviations</a> détermine
   l'ensemble des abréviations actives. Bien que tout utilisateur de la base
   puisse modifier ce paramètre, les valeurs possibles sont
   sous le contrôle de l'administrateur de bases de données  --  ce sont en fait
   les noms des fichiers de configuration stockés dans
   <code class="filename">.../share/timezonesets/</code> du répertoire d'installation.
   En ajoutant ou en modifiant les fichiers de ce répertoire, l'administrateur
   peut définir les règles d'abréviation des fuseaux horaires.
  </p><p>
   <code class="varname">timezone_abbreviations</code> peut prendre tout nom
   de fichier situé dans <code class="filename">.../share/timezonesets/</code>, sous
   réserve que ce nom soit purement alphabétique. (L'interdiction de
   caractères non alphabétique dans <code class="varname">timezone_abbreviations</code>
   empêche la lecture de fichiers en dehors du répertoire prévu et
   celle de fichiers de sauvegarde ou autre.)
  </p><p>
   Un fichier d'abréviation de zones horaires peut contenir des lignes blanches
   et des commentaires (commençant avec un <code class="literal">#</code>). Les
   autres lignes doivent suivre l'un des formats suivants :

   </p><pre class="synopsis">
<em class="replaceable"><code>abréviation_fuseau_horaire</code></em> <em class="replaceable"><code>décalage</code></em>
<em class="replaceable"><code>abréviation_fuseau_horaire</code></em> <em class="replaceable"><code>décalage</code></em> D
<em class="replaceable"><code>abréviation_fuseau_horaire</code></em> <em class="replaceable"><code>nom_fuseau_horaire</code></em>
@INCLUDE <em class="replaceable"><code>nom_fichier</code></em>
@OVERRIDE
   </pre><p>
  </p><p>
   Un <em class="replaceable"><code>abréviation_fuseau_horaire</code></em> n'est que
   l'abréviation définie. Le <em class="replaceable"><code>décalage</code></em> est un entier
   donnant le décalage en secondes à partir d'UTC, une valeur positive
   signifiant à l'est de Greenwich, une valeur négative à l'ouest. Ainsi,
   -18000 représente cinq heures à l'ouest de Greenwich, soit l'heure standard
   de la côte ouest nord américaine. <code class="literal">D</code> indique que le nom
   du fuseau représente une heure soumise à des règles de changement d'heure
   plutôt que l'heure standard.
  </p><p>
   Autrement, un <em class="replaceable"><code>nom_fuseau_horaire</code></em> peut être
   indiqué, référençant un nom de fuseau horaire défini dans la base de
   données IANA. La définition du fuseau est consultée pour voir si
   l'abréviation est ou était utilisée pour ce fuseau et, si c'est bien le
   cas, la signification appropriée est utilisée  --  la signification qui
   était utilisée pour l'horodatage dont la valeur était en cours de
   détermination ou la signification utilisée immédiatement avant ça si elle
   n'était pas actuelle à ce moment, ou la signification la plus ancienne si
   elle était utilisée seulement après ce moment. Ce comportement est
   essentiel pour gérer les abréviations dont la signification a varié dans
   l'histoire. Il est aussi permis de définir une abréviation en terme de nom
   de fuseau horaire pour lequel cette abréviation n'apparaît pas ; alors
   utiliser l'abréviation est équivalent à écrire le nom du fuseau horaire.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Utiliser un entier simple pour le <em class="replaceable"><code>décalage</code></em> est
    préféré lors de la définition d'une abréviation dont le décalage à partir
    d'UTC n'a jamais changé, car ce type d'abréviation est bien moins coûteuse
    à traiter que celles qui réclament de consulter la définition du fuseau
    horaire.
   </p></div><p>
   La syntaxe <code class="literal">@INCLUDE</code> autorise l'inclusion d'autres fichiers
   du répertoire <code class="filename">.../share/timezonesets/</code>. Les inclusions
   peuvent être imbriquées jusqu'à une certaine profondeur.
  </p><p>
   La syntaxe <code class="literal">@OVERRIDE</code> indique que les entrées suivantes
   du fichier peuvent surcharger les entrées précédentes (c'est-à-dire des
   entrées obtenues à partir de fichiers inclus). Sans cela, les définitions en
   conflit au sein d'une même abréviation lèvent une erreur.
  </p><p>
   Dans une installation non modifiée, le fichier <code class="filename">Default</code>
   contient toutes les abréviations de fuseaux horaire, sans conflit, pour la
   quasi-totalité du monde. Les fichiers supplémentaires <code class="filename">Australia</code>
   et <code class="filename">India</code> sont fournis pour ces régions : ces
   fichiers incluent le fichier <code class="literal">Default</code> puis
   ajoutent ou modifient les fuseaux horaires si nécessaire.
  </p><p>
   Pour des raisons de référence, une installation standard contient aussi
   des fichiers <code class="filename">Africa.txt</code>, <code class="filename">America.txt</code>,
   etc. qui contiennent des informations sur les abréviations connues et
   utilisées en accord avec la base de données de fuseaux horaires
   IANA. Les définitions des noms de zone trouvées dans ces
   fichiers peuvent être copiées et collées dans un fichier de configuration
   personnalisé si nécessaire. Il ne peut pas être fait directement référence
   à ces fichiers dans le paramètre
   <code class="varname">timezone_abbreviations</code> à cause du point dans leur nom.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Si une erreur survient lors de la lecture des abréviations de
    fuseaux horaires, aucune nouvelle valeur n'est acceptée mais les anciennes
    sont conservées. Si l'erreur survient au démarrage de la base, celui-ci échoue.
   </p></div><div class="caution"><h3 class="title">Attention</h3><p>
    Les abréviations de fuseau horaire définies dans le fichier de configuration
    surchargent les informations sans fuseau définies nativement dans
    <span class="productname">PostgreSQL</span>.
    Par exemple, le fichier de configuration <code class="filename">Australia</code>
    définit <code class="literal">SAT</code> (<span class="foreignphrase"><em class="foreignphrase">South Australian Standard
     Time</em></span>, soit l'heure standard pour l'Australie du sud). Si
    ce fichier est actif, <code class="literal">SAT</code> n'est plus reconnu comme
    abréviation de samedi (<span class="foreignphrase"><em class="foreignphrase">Saturday</em></span>).
   </p></div><div class="caution"><h3 class="title">Attention</h3><p>
    Si les fichiers de <code class="filename">.../share/timezonesets/</code> sont
    modifiés, il revient à l'utilisateur de procéder à leur sauvegarde  -- 
    une sauvegarde normale de base n'inclut pas ce répertoire.
   </p></div></div></div></body></html>