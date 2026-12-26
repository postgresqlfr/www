<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>29.1. Déterminer l'utilisation des disques</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="diskusage.html" title="Chapitre 29. Surveiller l'utilisation des disques" /><link rel="next" href="disk-full.html" title="29.2. Panne pour disque saturé" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="diskusage.html">Surveiller l'utilisation des disques</a></span> » <span class="breadcrumb-node">Déterminer l'utilisation des disques</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="diskusage.html" title="Chapitre 29. Surveiller l'utilisation des disques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="diskusage.html" title="Chapitre 29. Surveiller l'utilisation des disques">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="disk-full.html" title="29.2. Panne pour disque saturé">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 29. Surveiller l'utilisation des disques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 29.2. Panne pour disque saturé</td></tr></table></div><div class="sect1" id="DISK-USAGE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">29.1. Déterminer l'utilisation des disques <a href="#DISK-USAGE" class="id_link">#</a></h2></div></div></div><a id="id-1.6.16.3.2" class="indexterm"></a><p>
   Chaque table possède un fichier principal (<span class="foreignphrase"><em class="foreignphrase">heap</em></span>)
   dans lequel la majorité
   des données sont stockées. Si la table a des colonnes potentiellement
   grandes en taille, il pourrait aussi y avoir un fichier
   <acronym class="acronym">TOAST</acronym> associé à la
   table. Ce fichier permet de stocker les valeurs trop larges pour tenir
   dans la table principale (voir la <a class="xref" href="storage-toast.html" title="73.2. TOAST">Section 73.2</a>).
   Si la table <acronym class="acronym">TOAST</acronym> existe, un index valide lui est associé.
   Des index peuvent également être associés à la table de base.
   Chaque table ou index est stocké dans un fichier distinct  -- 
   voire plus si la taille du fichier dépasse 1 Go.
   Les conventions de nommage de ces fichiers sont décrites dans la
   <a class="xref" href="storage-file-layout.html" title="73.1. Emplacement des fichiers de la base de données">Section 73.1</a>.
  </p><p>
   L'espace disque peut être surveillé de trois façons différentes :
   en utilisant les fonctions SQL listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-DBSIZE" title="Tableau 9.96. Fonctions de taille des objets">Tableau 9.96</a>, en utilisant le module <a class="xref" href="oid2name.html" title="oid2name"><span class="refentrytitle">oid2name</span></a>
   ou en inspectant manuellement les
   catalogues système. Les fonctions SQL sont les plus simples à utiliser
   et sont généralement recommandées. Le reste de cette section montre
   comment le faire en inspectant les catalogues système.
  </p><p>
   Sur une base de données
   récemment «  nettoyée  » (<code class="command">VACUUM</code>) ou
   «  analysée  » (<code class="command">ANALYZE</code>),
   <span class="application">psql</span> permet de lancer des
   requêtes pour voir l'occupation disque d'une table :
   </p><pre class="programlisting">SELECT pg_relation_filepath(oid), relpages FROM pg_class WHERE relname = 'customer';

 pg_relation_filepath | relpages
----------------------+----------
 base/16384/16806     |       60
(1 row)
   </pre><p>
   Chaque page a une taille de 8 ko, typiquement. (Rappelez-vous que
   <code class="structfield">relpages</code> est seulement mis à jour par
   <code class="command">VACUUM</code>, <code class="command">ANALYZE</code> et quelques commandes
   DDL telles que <code class="command">CREATE INDEX</code>.)  Le chemin du fichier n'a
   d'intérêt que si vous voulez examiner directement le fichier de la table.
  </p><p>
   Pour connaître l'espace disque utilisé par les tables
   <acronym class="acronym">TOAST</acronym>, on utilise une requête similaire à la suivante :
   </p><pre class="programlisting">SELECT relname, relpages
FROM pg_class,
     (SELECT reltoastrelid
      FROM pg_class
      WHERE relname = 'customer') AS ss
WHERE oid = ss.reltoastrelid OR
      oid = (SELECT indexrelid
             FROM pg_index
             WHERE indrelid = ss.reltoastrelid)
ORDER BY relname;

       relname        | relpages
----------------------+----------
 pg_toast_16806       |        0
 pg_toast_16806_index |        1</pre><p>
  </p><p>
   On peut aussi facilement afficher la taille des index :
</p><pre class="programlisting">SELECT c2.relname, c2.relpages
FROM pg_class c, pg_class c2, pg_index i
WHERE c.relname = 'customer' AND
      c.oid = i.indrelid AND
      c2.oid = i.indexrelid
ORDER BY c2.relname;

       relname     | relpages
-------------------+----------
 customer_id_index |       26</pre><p>
  </p><p>
   Les tables et les index les plus volumineux sont repérés à l'aide de la requête
   suivante :
</p><pre class="programlisting">SELECT relname, relpages
FROM pg_class
ORDER BY relpages DESC;

       relname        | relpages
----------------------+----------
 bigtable             |     3290
 customer             |     3144</pre><p>
  </p></div></div></body></html>