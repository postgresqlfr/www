---
title: "F.41. spi -- exemples et fonctionnalités du Server Programming Interface"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">spi  --  exemples et fonctionnalités du Server Programming Interface</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/contrib-spi.html">17</a> / <a href="../16/contrib-spi.html">16</a> / <a href="../15/contrib-spi.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sepgsql.html" title="F.40. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.40. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/contrib-spi.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sslinfo.html" title="F.42. sslinfo  --  obtenir des informations SSL du client">F.42. sslinfo  --  obtenir des informations SSL du client <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.41\. spi \-\- exemples et fonctionnalités du Server Programming Interface { id="CONTRIB-SPI" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-REFINT">F.41.1. refint  --  fonctions de codage de l'intégrité
   référentielle</a></span></dt><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-AUTOINC">F.41.2. autoinc  --  fonctions pour l'incrémentation automatique
   d'un champ</a></span></dt><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-INSERT-USERNAME">F.41.3. insert_username  --  fonctions pour tracer les utilisateurs qui
   ont modifié une table</a></span></dt><dt><span class="sect2"><a href="contrib-spi.html#CONTRIB-SPI-MODDATETIME">F.41.4. moddatetime  --  fonctions pour tracer la date et l'heure
   de la dernière modification</a></span></dt></dl></div><a id="id-1.11.7.52.2" class="indexterm"></a><p>
  Le module <span class="application">spi</span> fournit plusieurs exemples
  fonctionnels d'utilisation de l'<a class="link" href="spi.html" title="Chapitre 45. Interface de programmation serveur">interface de
   programmation du serveur (<span class="foreignphrase"><em class="foreignphrase">Server Programming
    Interface</em></span>)</a> (<acronym class="acronym">SPI</acronym>) et des
  triggers. Bien que ces fonctions aient un
  intérêt certain, elles sont encore plus utiles en tant qu'exemples
  à modifier pour atteindre ses propres buts. Les fonctions sont suffisamment
  généralistes pour être utilisées avec une table quelconque, mais la création d'un
  trigger impose que les noms des tables et des champs soient précisés
  (comme cela est décrit ci-dessous).
 </p><p>
  Chaque groupe de fonctions décrit ci-dessous est fourni comme une extension
  installable séparément.
 </p></div>

### F\.41\.1\. refint \-\- fonctions de codage de l'intégrité référentielle { id="CONTRIB-SPI-REFINT" }

<div class="pgContent"><p>
   <code class="function">check_primary_key()</code> et
   <code class="function">check_foreign_key()</code> sont utilisées pour vérifier les
   contraintes de clé étrangère. (Cette fonctionnalité est dépassée depuis
   longtemps par le mécanisme interne, mais le module conserve un rôle
   d'exemple.) Ce module sera supprimée dans
   <span class="productname">PostgreSQL</span> 20.)
  </p><div class="note"><h3 class="title">Note</h3><p>
    <code class="filename">refint</code> requiert un
    <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.10.6. Utilisation">modèle d'utilisation sécurisée du
    schéma</a> et les types de données où l'opérateur d'égalité est
    nommé <code class="literal">=</code>.
   </p></div><p>
   <code class="function">check_primary_key()</code> vérifie la table de référence.
   Pour l'utiliser, on crée un trigger <code class="literal">AFTER INSERT OR UPDATE</code>
   qui utilise cette fonction sur une table référençant une autre table.
   En arguments du trigger, on trouve : le nom de la colonne
   de la table référençant qui forme la clé étrangère, le nom de la table
   référencée et le nom de la colonne de la table référencée qui forme la
   clé primaire/unique. Il peut y avoir plusieurs colonnes. Pour gérer
   plusieurs clés étrangères, on crée un trigger pour chaque référence.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les arguments de nom de la table et des colonnes
    <span class="emphasis"><em>référencés</em></span> à <code class="function">check_primary_key()</code>
    sont copiés tels quels dans les requêtes SQL générées en interne et, de ce
    fait, doivent être entre guillemets doubles par l'utilisateur si nécessaire
    dans la commande <code class="command">CREATE TRIGGER</code>. Voir
    <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a> pour plus d'informations sur la
    mise entre guillemets des identifiants SQL. Inversement, les arguments des
    noms de colonne de la table <span class="emphasis"><em>référençante</em></span> ne doivent pas
    être entre guillemets doubles. Voir l'exemple suivant d'utilisation correcte
    de <code class="function">check_primary_key()</code> :
</p><pre class="programlisting">
CREATE TRIGGER mytrigger
BEFORE INSERT OR UPDATE ON referencing_table
FOR EACH ROW EXECUTE PROCEDURE
check_primary_key (
    'column A', 'column B',         -- colonnes de la table référençante
    'myschema."referenced table"',  -- table référencée
    '"column A"', '"column B"'      -- colonnes de la table référencée
);
</pre><p>
   </p></div><p>
   <code class="function">check_foreign_key()</code> vérifie la table référencée.
   Pour l'utiliser, on crée un trigger <code class="literal">AFTER DELETE OR UPDATE</code>
   qui utilise cette fonction sur une table référencée par d'autres tables.
   En arguments du trigger, on trouve : le nombre de tables référençant pour
   lesquelles la fonction réalise la vérification, l'action à exécuter si une clé
   de référence est trouvée (<code class="literal">cascade</code>  --  pour supprimer
   une ligne qui référence, <code class="literal">restrict</code>  --  pour annuler la
   transaction si des clés de référence existent, <code class="literal">setnull</code>
    --  pour initialiser les champs des clés référençant à NULL), les noms
   des colonnes de la table surveillées par le trigger, colonnes qui
   forment la clé primaire/unique, puis le nom de la table référençant et les noms des
   colonnes (répétés pour autant de tables référençant que cela est précisé par
   le premier argument). Les colonnes de clé
   primaire/unique doivent être marquées NOT NULL et posséder un index
   d'unicité.
  </p><p>
   Notez que si ces triggers sont exécutés à partir d'un autre trigger
   <code class="literal">BEFORE</code>, ils peuvent échouer de façon inattendue. Par
   exemple, si un utilisateur insère row1 et que le trigger
   <code class="literal">BEFORE</code> insère row2 et appelle un trigger avec la fonction
   <code class="function">check_foreign_key()</code>, la fonction
   <code class="function">check_foreign_key()</code> ne verra pas la ligne row1 et
   échouera.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le nom de la table et colonne <span class="emphasis"><em>référençante</em></span> en arguments
    de <code class="function">check_foreign_key()</code> sont copiés tels quels dans
    les requêtes SQL générées en interne et doivent de ce fait être mises entre
    guillemets doubles par l'utilisateur si nécessaire dans la commande
    <code class="command">CREATE TRIGGER</code>. Voir
    <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-IDENTIFIERS" title="4.1.1. identificateurs et mots-clés">Section 4.1.1</a> pour plus d'informations sur la mise
    entre guillemets des identifiants SQL. À l'inverse, le nom de colonne
    <span class="emphasis"><em>référencée</em></span> en argument ne doit pas être mis entre
    guillemets doubles. Voir l'exemple suivant d'utilisation correcte de
    <code class="function">check_foreign_key()</code> :
</p><pre class="programlisting">
CREATE TRIGGER mytrigger
BEFORE DELETE OR UPDATE ON referenced_table
FOR EACH ROW EXECUTE PROCEDURE
check_foreign_key (
    1,                              -- nombre de tables référençantes
    'cascade',                      -- action
    'column A', 'column B',         -- colonnes référencées
    'myschema."referencing table"', -- table référençante
    '"column A"', '"column B"'      -- colonnes de la table référençante
);
</pre><p>
   </p></div><p>
   Il y a des exemples dans <code class="filename">refint.example</code>.
  </p></div>

### F\.41\.2\. autoinc \-\- fonctions pour l'incrémentation automatique d'un champ { id="CONTRIB-SPI-AUTOINC" }

<div class="pgContent"><p>
   <code class="function">autoinc()</code> est un trigger qui stocke la prochaine valeur
   d'une séquence dans un champ de type integer. Cela recouvre quelque peu la
   fonctionnalité interne de la colonne <span class="quote">« <span class="quote">serial</span> »</span>, mais ce n'est pas
   strictement identique. Le trigger remplacera la valeur du champ seulement si
   cette valeur est initialement à zéro ou NULL (après l'action de l'instruction
   SQL qui a inséré ou modifié la ligne). De plus, si la prochaine valeur de la
   séquence vaut zéro, <code class="function">nextval()</code> sera appelée une deuxième
   fois pour obtenir une valeur différente de zéro.
  </p><p>
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE INSERT</code> (ou
   en option <code class="literal">BEFORE INSERT OR UPDATE</code>) qui utilise cette
   fonction. Le trigger accepte deux arguments : le nom de la
   colonne de type integer à modifier et le nom de la séquence qui fournit
   les valeurs. (En fait, plusieurs paires de noms peuvent être indiquées pour
   actualiser plusieurs colonnes.)
  </p><p>
   Un exemple est fourni dans <code class="filename">autoinc.example</code>.
  </p></div>

### F\.41\.3\. insert\_username \-\- fonctions pour tracer les utilisateurs qui ont modifié une table { id="CONTRIB-SPI-INSERT-USERNAME" }

<div class="pgContent"><p>
   <code class="function">insert_username()</code> est un trigger qui stocke le
   nom de l'utilisateur courant dans un champ texte. C'est utile pour
   savoir quel est le dernier utilisateur à avoir modifié une ligne particulière d'une
   table.
  </p><p>
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE INSERT</code> et/ou
   <code class="literal">UPDATE</code> qui utilise cette fonction. Le trigger prend
   pour seul argument le nom de la colonne texte à modifier.
  </p><p>
   Un exemple est fourni dans <code class="filename">insert_username.example</code>.
  </p></div>

### F\.41\.4\. moddatetime \-\- fonctions pour tracer la date et l'heure de la dernière modification { id="CONTRIB-SPI-MODDATETIME" }

<div class="pgContent"><p>
   <code class="function">moddatetime()</code> est un trigger qui stocke la date et
   l'heure de la dernière modification dans un champ de type
   <code class="type">timestamp</code>. C'est utile pour savoir quand a eu lieu la
   dernière modification sur une ligne particulière d'une table.
  </p><p>
   Pour l'utiliser, on crée un trigger <code class="literal">BEFORE UPDATE</code> qui
   utilise cette fonction. Le trigger prend pour seul argument le
   nom de la colonne de type à modifier.
   La colonne doit être de type <code class="type">timestamp</code> ou <code class="type">timestamp with
    time zone</code>.
  </p><p>
   Un exemple est fourni dans <code class="filename">moddatetime.example</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sepgsql.html" title="F.40. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.40. sepgsql  -- 
   module de sécurité SELinux pour le contrôle d&#x27;accès basé sur les labels</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/contrib-spi.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sslinfo.html" title="F.42. sslinfo  --  obtenir des informations SSL du client">F.42. sslinfo  --  obtenir des informations SSL du client <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/contrib-spi.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/contrib-spi.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
