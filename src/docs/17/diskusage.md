---
title: "27.6. Surveiller l'utilisation du disque"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="monitoring.html">Superviser l'activité de la base de données</a></span> » <span class="breadcrumb-node">Surveiller l'utilisation du disque</span><div class="supported-versions">Supported Versions: <a href="../18/diskusage.html">18</a> / <strong>17</strong> / <a href="../16/diskusage.html">16</a> / <a href="../15/diskusage.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="dynamic-trace.html" title="27.5. Traces dynamiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 27.5. Traces dynamiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="monitoring.html" title="Chapitre 27. Superviser l&#x27;activité de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/diskusage.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="wal.html" title="Chapitre 28. Fiabilité et journaux de transaction">Chapitre 28. Fiabilité et journaux de transaction <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
</p></div>

```sql
SELECT pg_relation_filepath(oid), relpages FROM pg_class WHERE relname = 'customer';

 pg_relation_filepath | relpages
----------------------+----------
 base/16384/16806     |       60
(1 row)
```

<div class="pgContent"><p>
    Chaque bloc fait habituellement 8 Ko. (Pour rappel,
    <code class="structfield">relpages</code> est seulement mis à jour par les
    commandes <code class="command">VACUUM</code>, <code class="command">ANALYZE</code> et quelques
    commandes DDL telles que <code class="command">CREATE INDEX</code>.) Le chemin du
    fichier est intéressant si vous souhaitez examiner le fichier de la table
    directement sur le disque.
   </p><p>
    Pour afficher l'espace utilisé par les tables <acronym class="acronym">TOAST</acronym>,
    utilisez la requête suivante :
</p></div>

```sql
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
```

<div class="pgContent"><p>
   </p><p>
    Vous pouvez aisément afficher les tailles des index :
</p></div>

```sql
SELECT c2.relname, c2.relpages
FROM pg_class c, pg_class c2, pg_index i
WHERE c.relname = 'customer' AND
      c.oid = i.indrelid AND
      c2.oid = i.indexrelid
ORDER BY c2.relname;

      relname      | relpages
-------------------+----------
 customer_id_index |       26
```

<div class="pgContent"><p>
   </p><p>
    Il est facile de trouver vos tables et index les plus volumineux en
    utilisant cette requête :
</p></div>

```sql
SELECT relname, relpages
FROM pg_class
ORDER BY relpages DESC;

       relname        | relpages
----------------------+----------
 bigtable             |     3290
 customer             |     3144
```

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="dynamic-trace.html" title="27.5. Traces dynamiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 27.5. Traces dynamiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="monitoring.html" title="Chapitre 27. Superviser l&#x27;activité de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/diskusage.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="wal.html" title="Chapitre 28. Fiabilité et journaux de transaction">Chapitre 28. Fiabilité et journaux de transaction <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/diskusage.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/monitoring.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
