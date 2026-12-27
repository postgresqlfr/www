---
title: "27.6. Surveiller l'utilisation du disque"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="monitoring.html">Superviser l'activité de la base de données</a></span> » <span class="breadcrumb-node">Surveiller l'utilisation du disque</span><div class="supported-versions">Supported Versions: <a href="../18/diskusage.html">18</a> / <strong>17</strong> / <a href="../16/diskusage.html">16</a> / <a href="../15/diskusage.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dynamic-trace.html" title="27.5. Traces dynamiques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="monitoring.html" title="Chapitre 27. Superviser l'activité de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="wal.html" title="Chapitre 28. Fiabilité et journaux de transaction">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">27.5. Traces dynamiques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 28. Fiabilité et journaux de transaction</td></tr></table></div></div>

## 27\.6\. Surveiller l'utilisation du disque { id="DISKUSAGE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="diskusage.html#DISK-USAGE">27.6.1. Déterminer l'utilisation du disque</a></span></dt><dt><span class="sect2"><a href="diskusage.html#DISK-FULL">27.6.2. Échecs pour cause de disque plein</a></span></dt></dl></div><p>
   Cette section discute de la surveillance de l'utilisation du disque sur un
   système de bases de données <span class="productname">PostgreSQL</span>.
  </p></div>

### 27\.6\.1\. Déterminer l'utilisation du disque { id="DISK-USAGE" }

<div class="pgContent"><a id="id-1.6.14.11.3.2" class="indexterm"></a><p>
    Chaque table a un fichier disque primaire où la plupart des données est
    enregistrée. Si la table a des colonnes potentiellement volumineuses,
    un fichier <acronym class="acronym">TOAST</acronym>, associé à la table, est utilisé pour
    enregistrer les valeurs trop volumineuses pour tenir confortablement dans
    le fichier principal (voir <a class="xref" href="storage-toast.html" title="65.2. TOAST">Section 65.2</a>). Il existe
    un index sur la table <acronym class="acronym">TOAST</acronym>. Il peut aussi y avoir
    des index sur la table de base. Chaque table et index sont enregistrés dans
    un fichier séparé sur disque  --  potentiellement plus d'un fichier, si
    le fichier dépasse 1 Go. Les conventions de nommage de ces fichiers sont
    décrits dans <a class="xref" href="storage-file-layout.html" title="65.1. Emplacement des fichiers de la base de données">Section 65.1</a>.
   </p><p>
    Vous pouvez superviser l'espace disque de trois façons : en utilisant
    les fonctions SQL listées dans <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-DBSIZE" title="Tableau 9.100. Fonctions de taille des objets">Tableau 9.100</a>, en
    utilisant le module <a class="xref" href="oid2name.html" title="oid2name"><span class="refentrytitle">oid2name</span></a> ou en inspectant manuellement
    les catalogues systèmes. Les fonctions SQL sont le moyen le plus simple à
    utiliser et sont de ce fait les plus fréquemment recommendées. Le reste de
    cette section montre comment le faire à partir d'une inspection des
    catalogues systèmes.
   </p><p>
    En utilisant <span class="application">psql</span> sur une base récemment traitée
    par un VACUUM ou un ANALYZE, vous pouvez lancer la requête suivante pour
    voir l'utilisation disque d'une table :
</p><pre class="programlisting">
SELECT pg_relation_filepath(oid), relpages FROM pg_class WHERE relname = 'customer';

 pg_relation_filepath | relpages
----------------------+----------
 base/16384/16806     |       60
(1 row)
</pre><p>
    Chaque bloc fait habituellement 8 Ko. (Pour rappel,
    <code class="structfield">relpages</code> est seulement mis à jour par les
    commandes <code class="command">VACUUM</code>, <code class="command">ANALYZE</code> et quelques
    commandes DDL telles que <code class="command">CREATE INDEX</code>.) Le chemin du
    fichier est intéressant si vous souhaitez examiner le fichier de la table
    directement sur le disque.
   </p><p>
    Pour afficher l'espace utilisé par les tables <acronym class="acronym">TOAST</acronym>,
    utilisez la requête suivante :
</p><pre class="programlisting">
SELECT relname, relpages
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
 pg_toast_16806_index |        1
</pre><p>
   </p><p>
    Vous pouvez aisément afficher les tailles des index :
</p><pre class="programlisting">
SELECT c2.relname, c2.relpages
FROM pg_class c, pg_class c2, pg_index i
WHERE c.relname = 'customer' AND
      c.oid = i.indrelid AND
      c2.oid = i.indexrelid
ORDER BY c2.relname;

      relname      | relpages
-------------------+----------
 customer_id_index |       26
</pre><p>
   </p><p>
    Il est facile de trouver vos tables et index les plus volumineux en
    utilisant cette requête :
</p><pre class="programlisting">
SELECT relname, relpages
FROM pg_class
ORDER BY relpages DESC;

       relname        | relpages
----------------------+----------
 bigtable             |     3290
 customer             |     3144
</pre><p>
   </p></div>

### 27\.6\.2\. Échecs pour cause de disque plein { id="DISK-FULL" }

<div class="pgContent"><p>
    La tâche la plus importante en ce qui concerne la supervision des disques
    pour un administrateur de base de données est de s'assurer que le disque
    ne devienne pas plein. Un disque plein ne causera pas de corrution de
    données mais empêchera toute activité utile. Si le disque contenant les
    fichiers WAL devient plein, le serveur entre en mode panique et un arrêt
    survient.
   </p><p>
    Si vous ne pouvez pas libérer de l'espace sur le disque en supprimant
    d'autres choses, vous pouvez déplacer certains fichiers de la base vers
    d'autres systèmes de fichier en utilisant des tablespaces. Voir <a class="xref" href="manage-ag-tablespaces.html" title="22.6. Tablespaces">Section 22.6</a> pour plus d'informations sur cela.
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Certains systèmes de fichiers sont contre-performants quand ils sont
     pratiquement plein, donc n'attendez pas que le disque soit plein pour
     entrer en action.
    </p></div><p>
    Si votre système supporte des quotas disque par utilisateur, alors la base
    de données sera naturellement sujette à tout quota placé sur l'utilisateur
    qui exécute le serveur. Atteindre le quota aura les mêmes mauvais effets
    qu'un disque complètement plein.
   </p></div>
