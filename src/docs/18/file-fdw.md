---
title: "F.15. file_fdw -- accéder aux fichiers de données sur le système de fichiers du serveur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/file-fdw.html">17</a> / <a href="../16/file-fdw.html">16</a> / <a href="../15/file-fdw.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="earthdistance.html" title="F.14. earthdistance  --  calculer les distances circulaires">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="fuzzystrmatch.html" title="F.16. fuzzystrmatch  --  déterminer les similarités et les distances&#10; sur des chaînes de caractères">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.14. earthdistance  --  calculer les distances circulaires </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> F.16. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères</td></tr></table></div></div>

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
</pre></div></div><br class="example-break" /></div>
