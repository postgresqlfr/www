---
title: "F.15. file_fdw -- accéder aux fichiers de données sur le système de fichiers du serveur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/file-fdw.html">17</a> / <a href="../16/file-fdw.html">16</a> / <a href="../15/file-fdw.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="earthdistance.html" title="F.14. earthdistance  --  calculer les distances circulaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.14. earthdistance  --  calculer les distances circulaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/file-fdw.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="fuzzystrmatch.html" title="F.16. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères">F.16. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.15\. file\_fdw \-\- accéder aux fichiers de données sur le système de fichiers du serveur { id="FILE-FDW" }

<div class="pgContent"><a id="id-1.11.7.26.2" class="indexterm"></a><p>
  Le module <code class="filename">file_fdw</code> fournit le wrapper de données distantes
  <code class="function">file_fdw</code>, qui peut être utilisé pour accéder à des fichiers de
  données situées sur le système de fichiers du serveur, ou pour exécuter des
  programmes sur le serveur et lire leur sortie. Les fichiers de données ou
  program output doivent être dans un format qui puisse être lu par
  <code class="command">COPY FROM</code>; voyez <a class="xref" href="sql-copy.html" title="COPY"><span class="refentrytitle">COPY</span></a> pour les
  détails.  L'accès à ce type de fichier se fait uniquement en lecture seule.
 </p><p>
  Une table distante créée en utilisant ce wrapper peut avoir les options suivantes:
 </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">filename</code></span></dt><dd><p>
     Spécifie le fichier devant être lu. Les chemins relatifs sont relatifs au
     répertoire principal des données. <code class="literal">filename</code> ou
     <code class="literal">program</code> doit être spécifié, mais pas les deux en même
     temps.
    </p></dd><dt><span class="term"><code class="literal">program</code></span></dt><dd><p>
     Spécifie la commande à exécuter. La sortie standard de cette commande sera lue
     comme si <code class="command">COPY FROM PROGRAM</code> était utilisé. Il est nécessaire
     d'indiquer soit <code class="literal">program</code> soit <code class="literal">filename</code>
     mais pas les deux.
    </p></dd><dt><span class="term"><code class="literal">force_null</code></span></dt><dd><p>
     C'est une option booléenne. Si elle vaut vrai, cela signifie que les valeurs
     de la colonne qui correspondent à la chaîne NULL sont retournées comme
     <code class="literal">NULL</code> même si la valeur est entourée de guillemets. Sans
     cette option, seules les valeurs non entourées de guillemets qui correspondent
     à la chaîne NULL seront retournées comme <code class="literal">NULL</code>.
     Cela a le même effet que de spécifier les colonnes dans l'option
     <code class="literal">FORCE_NULL</code> de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">format</code></span></dt><dd><p>
     Spécifie le format des données, comme dans l'option <code class="literal">FORMAT</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">header</code></span></dt><dd><p>
     Spécifie si les données ont une ligne d'entête, comme l'option <code class="literal">HEADER</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">delimiter</code></span></dt><dd><p>
     Spécifie le caractère délimiteur des données, comme l'option <code class="literal">DELIMITER</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">quote</code></span></dt><dd><p>
     Spécifie le caractère guillemet, comme l'option <code class="literal">QUOTE</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">escape</code></span></dt><dd><p>
     Spécifie le caractère d'échappement des données, comme l'option <code class="literal">ESCAPE</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">null</code></span></dt><dd><p>
     Spécifie la chaîne null des données, comme l'option <code class="literal">NULL</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">default</code></span></dt><dd><p>
     Spécifie la chaîne représentant une valeur par défaut, identique à l'option
     <code class="literal">DEFAULT</code> de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">encoding</code></span></dt><dd><p>
     Spécifie l'encodage des données, comme l'option <code class="literal">ENCODING</code>
     de la commande <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">on_error</code></span></dt><dd><p>
     Spécifie le comportement si une erreur est générée pendant la conversion de
     la valeur en entrée de la colonne dans son type de données, tout comme
     l'option <code class="literal">ON_ERROR</code> de <code class="command">COPY</code>
    </p></dd><dt><span class="term"><code class="literal">reject_limit</code></span></dt><dd><p>
     Spécifie le nombre maximum d'erreurs tolérées lors de la conversion de la
     valeur en entrée de la colonne dans son type de données, tout comme l'option
     <code class="literal">REJECT_LIMIT</code> de <code class="command">COPY</code>.
    </p></dd><dt><span class="term"><code class="literal">log_verbosity</code></span></dt><dd><p>
     Spécifie la quantité de messages émis par <code class="literal">file_fdw</code>, tout
     comme l'option <code class="literal">LOG_VERBOSITY</code> de <code class="command">COPY</code>.
    </p></dd></dl></div><p>
  Notez que, bien que <code class="command">COPY</code> autorise la spécification d'options
  comme <code class="literal">HEADER</code> sans valeur correspondante, la syntaxe des options
  de la table externe requiert la présence d'une valeur dans tous les cas. Pour
  activer les options de <code class="command">COPY</code> sans valeur, vous pouvez donner
  la valeur TRUE à la place, since all such options are Booleans.
 </p><p>
  Une colonne d'une table distante créée en utilisant ce wrapper peut avoir les
  options suivantes :
 </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">force_not_null</code></span></dt><dd><p>
     C'est une option booléenne. Si elle vaut true, cela signifie que les
     valeurs de la colonne ne doivent pas être comparées à celle de la
     chaîne NULL (autrement dit, l'option <code class="literal">null</code> au niveau
     de la table). Ceci a le même effet que de lister la colonne dans
     l'option <code class="literal">FORCE_NOT_NULL</code> de <code class="command">COPY</code>.
    </p></dd></dl></div><p>
  L'option <code class="literal">FORCE_QUOTE</code> de <code class="command">COPY</code> n'est
  pas supportée par <code class="literal">file_fdw</code> pour le moment.
 </p><p>
  Ces options ne peuvent être spécifiées que pour une table distante ou ses
  colonnes,
  pas comme options du wrapper de données distantes <code class="literal">file_fdw</code>,
  pas plus que comme des options d'un serveur ou d'un mapping d'utilisateur
  utilisant le wrapper.
 </p><p>
  Changer les options au niveau des tables nécessite l'attribut SUPERUSER ou
  avoir les droits du rôle <code class="literal">pg_read_server_files</code> (pour
  utiliser un fichier) ou du rôle
  <code class="literal">pg_execute_server_program</code> (pour utiliser un programme),
  pour des raisons de sécurité : seuls certains utilisateurs devraient
  pouvoir contrôler quel fichier est lu ou quel programme est exécuté. En
  principe, des utilisateurs standards devraient pouvoir modifier les autres
  options, mais ceci n'est pas supporté pour le moment.
 </p><p>
  Lorsque l'option <code class="literal">program</code> est spécifiée, gardez à l'esprit
  que la chaîne de texte est exécutée par le shell.  Si vous devez passer des
  arguments à la commande qui viennent d'une source non approuvée, vous devez
  prendre soin de supprimer ou échapper des caractères qui pourraient avoir une
  signification spéciale pour le shell.  Pour raisons de sécurité, il est
  préférable d'utiliser une chaîne de commande fixe comme argument, ou au moins
  d'éviter d'y fournir des données saisies par des utilisateurs.
 </p><p>
  Pour une table utilisant <code class="literal">file_fdw</code>, <code class="command">EXPLAIN</code> montre
  le nom du fichier devant être lu ou le programme à exécuter. Pour un fichier,
  à moins que <code class="literal">COSTS OFF</code> soit spécifié, la taille du fichier
  (en octets) est affichée aussi.
 </p><div class="example" id="id-1.11.7.26.14"><p class="title"><strong>Exemple F.1. Créer une table distante pour les journaux applicatifs PostgreSQL au format CSV</strong></p><div class="example-contents"><p>
   Une des utilisations évidentes de <code class="literal">file_fdw</code> est de rendre
   les journaux applicatifs de PostgreSQL disponibles sous la forme d'une
   table. Pour faire cela, vous devez tout d'abord <a class="link" href="runtime-config-logging.html#RUNTIME-CONFIG-LOGGING-CSVLOG" title="19.8.4. Utiliser les journaux au format CSV">enregistrer les traces au format
    CSV</a>. Nous appelerons le fichier de traces
   <code class="literal">pglog.csv</code>. Tout d'abord, installez l'extension
   <code class="literal">file_fdw</code> :
  </p><pre class="programlisting">
CREATE EXTENSION file_fdw;
  </pre><p>
   Ensuite créez un serveur de données distantes :

   </p><pre class="programlisting">
CREATE SERVER pglog FOREIGN DATA WRAPPER file_fdw;
   </pre><p>
  </p><p>
   Maintenant, vous pouvez créer la table de données distantes. En utilisant la
   commande <code class="command">CREATE FOREIGN TABLE</code>, vous devez définir les
   colonnes de la table, le nom du fichier CSV, et son format :

   </p><pre class="programlisting">
CREATE FOREIGN TABLE pglog (
  log_time timestamp(3) with time zone,
  user_name text,
  database_name text,
  process_id integer,
  connection_from text,
  session_id text,
  session_line_num bigint,
  command_tag text,
  session_start_time timestamp with time zone,
  virtual_transaction_id text,
  transaction_id bigint,
  error_severity text,
  sql_state_code text,
  message text,
  detail text,
  hint text,
  internal_query text,
  internal_query_pos integer,
  context text,
  query text,
  query_pos integer,
  location text,
  application_name text,
  backend_type text,
  leader_pid integer,
  query_id bigint
) SERVER pglog
OPTIONS ( filename 'log/pglog.csv', format 'csv' );
   </pre><p>
  </p><p>
   C'est tout  --  maintenant, vous pouvez lire le fichier en exécutant une
   requête sur cette table. Bien sûr, en production, vous aurez besoin de définir
   un moyen pour tenir compte de la rotation du fichier de traces.
  </p></div></div><br class="example-break" /><div class="example" id="id-1.11.7.26.15"><p class="title"><strong>Exemple F.2. Créer une table externe avec une option sur une colonne</strong></p><div class="example-contents"><p>
   Pour configurer l'option <code class="literal">force_null</code> pour une colonne,
   utilisez le mot-clé <code class="literal">OPTIONS</code>.
  </p><pre class="programlisting">
CREATE FOREIGN TABLE films (
 code char(5) NOT NULL,
 title text NOT NULL,
 rating text OPTIONS (force_null 'true')
) SERVER film_server
OPTIONS ( filename 'films/db.csv', format 'csv' );
</pre></div></div><br class="example-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="earthdistance.html" title="F.14. earthdistance  --  calculer les distances circulaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.14. earthdistance  --  calculer les distances circulaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/file-fdw.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="fuzzystrmatch.html" title="F.16. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères">F.16. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/file-fdw.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/file-fdw.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
