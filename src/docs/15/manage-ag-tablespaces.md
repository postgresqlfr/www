---
title: "23.6. Tablespaces"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Tablespaces</span><div class="supported-versions">Supported Versions: <a href="../18/manage-ag-tablespaces.html">18</a> / <a href="../17/manage-ag-tablespaces.html">17</a> / <a href="../16/manage-ag-tablespaces.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 23.5. Détruire une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="managing-databases.html" title="Chapitre 23. Administration des bases de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/manage-ag-tablespaces.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="charset.html" title="Chapitre 24. Localisation">Chapitre 24. Localisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 23\.6\. Tablespaces { id="MANAGE-AG-TABLESPACES" }

<div class="pgContent"><a id="id-1.6.10.9.2" class="indexterm"></a><p>
   Les tablespaces dans <span class="productname">PostgreSQL</span> permettent aux
   administrateurs de bases de données de définir l'emplacement dans le
   système de fichiers où seront stockés les fichiers représentant les objets
   de la base de données. Une fois créé, un tablespace peut être référencé
   par son nom lors de la création d'objets.
  </p><p>
   En utilisant les tablespaces, un administrateur peut contrôler les
   emplacements sur le disque d'une installation
   <span class="productname">PostgreSQL</span>. Ceci est utile dans au moins deux
   cas. Tout d'abord, si la partition ou le volume sur lequel le groupe a été
   initialisé arrive à court d'espace disque mais ne peut pas être étendu, un
   tablespace peut être créé sur une partition différente et utilisé jusqu'à
   ce que le système soit reconfiguré.
  </p><p>
   Deuxièmement, les tablespaces permettent à un administrateur d'utiliser sa
   connaissance des objets de la base pour optimiser les performances. Par
   exemple, un index qui est très utilisé peut être placé sur un disque très
   rapide et disponible, comme un périphérique mémoire. En même temps, une
   table stockant des données archivées et peu utilisée ou dont les
   performances ne portent pas à conséquence pourra être stockée sur un disque
   système plus lent, moins cher.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Même s'ils sont positionnés en dehors du répertoire de données principal
    de PostgreSQL, les tablespaces font partie intégrante de l'instance et
    <span class="emphasis"><em>ne peuvent pas</em></span> être considérés comme des ensembles
    autonomes de fichiers de données et ne peuvent par conséquent pas être
    rattachés à une autre instance ou sauvegardés individuellement.  De la
    même façon, si un tablespace est perdu (fichier supprimé, défaillance du
    disque dur, etc),  l'instance pourrait devenir illisible ou même incapable
    de démarrer.  Positionner un tablespace sur un système de fichiers
    temporaire comme un disque RAM met en péril la fiabilité de l'instance
    entière.
   </p></div><p>
   Pour définir un tablespace, utilisez la commande <a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>, par exemple :
   <a id="id-1.6.10.9.7.2" class="indexterm"></a>

</p></div>

```sql
CREATE TABLESPACE espace_rapide LOCATION '/ssd1/postgresql/data';
```

<div class="pgContent"><p>
   L'emplacement doit être un répertoire existant, dont le propriétaire doit
   être l'utilisateur du système d'exploitation démarrant
   <span class="productname">PostgreSQL</span>. Tous les objets créés par la suite
   dans le tablespace seront stockés dans des fichiers contenus dans ce
   répertoire. Cet emplacement ne doit pas être amovible ou volatile, sinon
   l'instance pourrait cesser de fonctionner si le tablespace venait à
   manquer ou être perdu.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il n'y a généralement aucune raison de créer plus d'un tablespace sur un
    système de fichiers logique car vous ne pouvez pas contrôler
    l'emplacement des fichiers individuels à l'intérieur de ce système de
    fichiers logique. Néanmoins, <span class="productname">PostgreSQL</span> ne
    vous impose aucune limitation et, en fait, il n'est pas directement
    conscient des limites du système de fichiers sur votre système. Il stocke
    juste les fichiers dans les répertoires que vous lui indiquez.
   </p></div><p>
   La création d'un tablespace lui-même doit être fait en tant que
   superutilisateur de la base de données mais, après cela, vous pouvez
   autoriser des utilisateurs standards de la base de données à l'utiliser.
   Pour cela, donnez-leur le droit <code class="literal">CREATE</code> sur le
   tablespace.
  </p><p>
   Les tables, index et des bases de données entières peuvent être affectés à
   des tablespaces particuliers. Pour cela, un utilisateur disposant du droit
   <code class="literal">CREATE</code> sur un tablespace donné doit passer le nom du
   tablespace comme paramètre de la commande. Par exemple, ce qui suit crée
   une table dans le tablespace <code class="literal">espace1</code> :
</p></div>

```sql
CREATE TABLE foo(i int) TABLESPACE espace1;
```

<div class="pgContent"><p>
  </p><p>
   Autrement, utilisez le paramètre <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> :
</p></div>

```sql
SET default_tablespace = espace1;
CREATE TABLE foo(i int);
```

<div class="pgContent"><p>
   Quand <code class="varname">default_tablespace</code> est configuré avec autre chose
   qu'une chaîne vide, il fournit une clause <code class="literal">TABLESPACE</code>
   implicite pour les commandes <code class="command">CREATE TABLE</code> et
   <code class="command">CREATE INDEX</code> qui n'en ont pas d'explicites.
  </p><p>
   Il existe aussi un paramètre <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a>, qui
   détermine l'emplacement des tables et index temporaires, ainsi les
   fichiers temporaires qui sont utilisés pour le tri de gros ensembles de
   données. Ce paramètre peut aussi contenir une liste de tablespaces, plutôt
   qu'une seule, pour que la charge associée aux objets temporaires soit
   répartie sur plusieurs tablespaces. Un membre de la liste est pris au
   hasard à chaque fois qu'un objet temporaire doit être créé.
  </p><p>
   Le tablespace associé avec une base de données est utilisé pour stocker
   les catalogues système de la base. De plus, il est l'espace par défaut
   pour les tables, index et fichiers temporaires créés à l'intérieur de
   cette base de données si aucune clause <code class="literal">TABLESPACE</code> n'est
   fournie et qu'aucune sélection n'est spécifiée par
   <code class="varname">default_tablespace</code> ou
   <code class="varname">temp_tablespaces</code> (comme approprié). Si une base de
   données est créée sans spécifier de tablespace pour elle, le serveur
   utilise le même tablespace que celui de la base modèle utilisée comme
   copie.
  </p><p>
   Deux tablespaces sont automatiquement créés lors de l'initialisation du
   cluster de bases de données. Le tablespace <code class="literal">pg_global</code>
   est utilisé pour les catalogues système partagés. Le tablespace
   <code class="literal">pg_default</code> est le tablespace par défaut des bases de
   données <code class="literal">template1</code> et <code class="literal">template0</code> (et,
   du coup, sera le tablespace par défaut pour les autres bases de données
   sauf en cas de surcharge par une clause <code class="literal">TABLESPACE</code> dans
   <code class="command">CREATE DATABASE</code>).
  </p><p>
   Une fois créé, un tablespace peut être utilisé à partir de toute base de
   données si l'utilisateur le souhaitant dispose du droit nécessaire. Ceci
   signifie qu'un tablespace ne peut pas supprimé tant que tous les objets de
   toutes les bases de données utilisant le tablespace n'ont pas été
   supprimés.
  </p><p>
   Pour supprimer un tablespace vide, utilisez la commande <a class="xref" href="sql-droptablespace.html" title="DROP TABLESPACE"><span class="refentrytitle">DROP TABLESPACE</span></a>.
  </p><p>
   Pour déterminer l'ensemble des tablespaces existants, examinez le
   catalogue système <a class="link" href="catalog-pg-tablespace.html" title="53.56. pg_tablespace"><code class="structname">pg_tablespace</code></a>,
   par exemple
</p><pre class="synopsis">SELECT spcname FROM pg_tablespace;</pre><p>
   La métacommande <code class="literal">\db</code> du programme <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> est aussi utile pour afficher les tablespaces
   existants.
  </p><p>
   <span class="productname">PostgreSQL</span> utilise des liens symboliques pour
   simplifier l'implémentation des tablespaces. Ceci signifie que les
   tablespaces peuvent être utilisés <span class="emphasis"><em>seulement</em></span> sur les
   systèmes supportant les liens symboliques.
  </p><p>
   Le répertoire <code class="filename">$PGDATA/pg_tblspc</code> contient des liens
   symboliques qui pointent vers chacun des tablespaces utilisateur dans le
   groupe. Bien que non recommandé, il est possible d'ajuster la
   configuration des tablespaces à la main en redéfinissant ces liens. Cette
   opération ne doit jamais être réalisée alors que le serveur est en cours
   d'exécution. Notez qu'avec les versions 9.1 et antérieures de PostgreSQL
   9.1, vous aurez aussi besoin de mettre à jour le catalogue
   <code class="structname">pg_tablespace</code> avec les nouveaux emplacements. (Si
   vous ne le faites pas, <code class="literal">pg_dump</code> continuera à afficher
   les anciens emplacements des tablespaces.)
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 23.5. Détruire une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="managing-databases.html" title="Chapitre 23. Administration des bases de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/manage-ag-tablespaces.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="charset.html" title="Chapitre 24. Localisation">Chapitre 24. Localisation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/manage-ag-tablespaces.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/manage-ag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
