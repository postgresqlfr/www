---
title: "COPY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">COPY</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-copy.html">17</a> / <a href="../16/sql-copy.html">16</a> / <a href="../15/sql-copy.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-commit-prepared.html" title="COMMIT PREPARED"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> COMMIT PREPARED</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-copy.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-create-access-method.html" title="CREATE ACCESS METHOD">CREATE ACCESS METHOD <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-COPY"></a><div class="titlepage"></div><a id="id-1.9.3.55.1" class="indexterm"></a></div>

## <span class="refentrytitle">COPY</span>

<div class="pgContent"><p>COPY — Copier des données depuis/vers un fichier vers/depuis une table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
COPY <em class="replaceable"><code>nom_table</code></em> [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    FROM { '<em class="replaceable"><code>nom_fichier</code></em>' | PROGRAM '<em class="replaceable"><code>commande</code></em>' | STDIN }
    [ [ WITH ] ( <em class="replaceable"><code>option</code></em> [, ...] ) ]
    [ WHERE <em class="replaceable"><code>condition</code></em> ]

COPY { <em class="replaceable"><code>nom_table</code></em> [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ] | ( <em class="replaceable"><code>requête</code></em> ) }
    TO { '<em class="replaceable"><code>nom_fichier</code></em>' | PROGRAM '<em class="replaceable"><code>commande</code></em>' | STDOUT }
    [ [ WITH ] ( <em class="replaceable"><code>option</code></em> [, ...] ) ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> fait partie
de :</span>

    FORMAT <em class="replaceable"><code>nom_format</code></em>
    FREEZE [ <em class="replaceable"><code>booléen</code></em> ]
    DELIMITER '<em class="replaceable"><code>caractère_délimiteur</code></em>'
    NULL '<em class="replaceable"><code>chaîne_null</code></em>'
    DEFAULT '<em class="replaceable"><code>chaîne_par_défaut</code></em>'
    HEADER [ <em class="replaceable"><code>boolean</code></em> | MATCH ]
    QUOTE '<em class="replaceable"><code>caractère_guillemet</code></em>'
    ESCAPE '<em class="replaceable"><code>caractère_échappement</code></em>'
    FORCE_QUOTE { ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) | * }
    FORCE_NOT_NULL { ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) | * }
    FORCE_NULL { ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) | * }
    ON_ERROR <em class="replaceable"><code>action_erreur</code></em>
    REJECT_LIMIT <em class="replaceable"><code>max_erreurs</code></em>
    ENCODING '<em class="replaceable"><code>nom_encodage</code></em>'
    LOG_VERBOSITY <em class="replaceable"><code>verbosite</code></em>
  </pre></div>

## Description { id="id-1.9.3.55.5" }

<div class="pgContent"><p>
   <code class="command">COPY</code> transfère des données entre les tables de
   <span class="productname">PostgreSQL</span> et les fichiers du système de
   fichiers standard. <code class="command">COPY TO</code> copie le contenu d'une table
   <span class="emphasis"><em>vers</em></span> un fichier tandis que <code class="command">COPY FROM</code> copie
   des données <span class="emphasis"><em>depuis</em></span> un fichier vers une table (ajoutant les
   données à celles déjà présentes dans la table). <code class="command">COPY TO</code>
   peut aussi copier le résultat d'une requête <code class="command">SELECT</code>.
  </p><p>
   Si une liste de colonnes est indiquée, <code class="command">COPY TO</code> copie
   seulement les données des colonnes spécifiées dans le fichier. Pour
   <code class="command">COPY FROM</code>, chaque champ du fichier est inséré, dans
   l'ordre, dans la colonne spécifiée. Les colonnes de la table non spécifiées
   dans la liste de colonnes de <code class="command">COPY FROM</code> recevront leur
   valeur par défaut.
  </p><p>
   La commande <code class="command">COPY</code> avec un nom de fichier force
   <span class="productname">PostgreSQL</span> à lire ou écrire directement
   dans un fichier. Il doit être accessible par l'utilisateur
   <span class="productname">PostgreSQL</span> (l'utilisateur exécutant le serveur)
   et le nom doit être spécifié du point de vue du serveur. Quand
   <code class="literal">PROGRAM</code> est indiqué, le serveur exécute la commande
   donnée, et lit la sortie standard du programme ou écrit dans l'entrée
   standard du programme. La commande doit être spécifiée du point de vue
   du serveur, et être exécutable par l'utilisateur
   <span class="productname">PostgreSQL</span>.
   Si <code class="literal">STDIN</code> ou <code class="literal">STDOUT</code> est indiqué,
   les données sont transmises au travers de la connexion entre le client et
   le serveur.
  </p><p>
   Chaque processus exécutant <code class="command">COPY</code> indiquera sa progression
   dans la vue <code class="structname">pg_stat_progress_copy</code>. Voir <a class="xref" href="progress-reporting.html#COPY-PROGRESS-REPORTING" title="27.4.3. Rapporter la progression de COPY">Section 27.4.3</a> pour les détails.
  </p><p>
    Par défaut, <code class="command">COPY</code> échouera s'il rencontre une erreur
    lors du traitement. Pour les cas où une tentative au mieux du chargement
    d'un fichier entier est souhaité, la clause <code class="literal">ON_ERROR</code>
    peut être utilisé pour proposer un autre comportement.
  </p></div>

## Paramètres { id="id-1.9.3.55.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Une liste optionnelle de colonnes à copier. Sans précision,
      toutes les colonnes de la table seront copiées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>requête</code></em></span></dt><dd><p>
      Une commande <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a>,
      <a class="link" href="sql-values.html" title="VALUES"><code class="command">VALUES</code></a>,
      <a class="link" href="sql-insert.html" title="INSERT"><code class="command">INSERT</code></a>,
      <a class="link" href="sql-update.html" title="UPDATE"><code class="command">UPDATE</code></a>,
      <a class="link" href="sql-delete.html" title="DELETE"><code class="command">DELETE</code></a> ou
      <a class="link" href="sql-merge.html" title="MERGE"><code class="command">MERGE</code></a>
      dont les résultats sont à copier.
      Notez que des parenthèses sont requises autour de la requête.
     </p><p>
      Pour les requêtes <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
      <code class="command">DELETE</code> et <code class="command">MERGE</code>, une clause
      <code class="literal">RETURNING</code> doit être fournie, et
      la relation cible ne doit avoir ni règle conditionnelle, ni règle
      <code class="literal">ALSO</code>, ni règle <code class="literal">INSTEAD</code> qui
      s'étend en plusieurs requêtes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fichier</code></em></span></dt><dd><p>
      Le chemin vers le fichier en entrée ou en sortie. Un nom de fichier en
      entrée peut avoir un chemin absolu ou relatif mais un nom de fichier en
      sortie doit absolument avoir un chemin absolu. Les utilisateurs Windows
      peuvent avoir besoin d'utiliser la syntaxe <code class="literal">E''</code> et de
      doubler tous les antislashs utilisés dans le nom du chemin.
     </p></dd><dt><span class="term"><code class="literal">PROGRAM</code></span></dt><dd><p>
      Une commande à exécuter. Avec <code class="command">COPY FROM</code>, l'entrée est
      lue de la sortie standard de la commande alors qu'avec <code class="command">COPY
       TO</code>, la sortie est écrite dans l'entrée standard de la commande.
     </p><p>
      Notez que la commande est appelée par le shell. Si vous avez besoin de
      passer des arguments qui viennent d'une source sans
      confiance, vous devez faire particulièrement attention à supprimer ou
      échapper tous les caractères spéciaux qui pourraient avoir une
      signification particulière pour le shell. Pour des raisons de sécurité,
      il est préférable d'utiliser une chaîne de commande fixe ou, tout du moins,
      d'éviter d'inclure une entrée utilisateur.
     </p></dd><dt><span class="term"><code class="literal">STDIN</code></span></dt><dd><p>
      Les données en entrée proviennent de l'application cliente.
     </p></dd><dt><span class="term"><code class="literal">STDOUT</code></span></dt><dd><p>
      Les données en sortie vont sur l'application cliente.
     </p></dd><dt><span class="term"><em class="replaceable"><code>boolean</code></em></span></dt><dd><p>
      Spécifie si l'option sélectionnée doit être activée ou non. Vous pouvez
      écrire <code class="literal">TRUE</code>, <code class="literal">ON</code> ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur <em class="replaceable"><code>boolean</code></em> peut aussi
      être omise, auquel cas la valeur <code class="literal">TRUE</code> est prise en
      compte.
     </p></dd><dt><span class="term"><code class="literal">FORMAT</code></span></dt><dd><p>
      Sélectionne le format des données pour la lecture ou l'écriture :
      <code class="literal">text</code>,
      <code class="literal">csv</code> (valeurs séparées par des virgules),
      ou <code class="literal">binary</code>.
      la valeur par défaut est <code class="literal">text</code>.
      Voir <a class="xref" href="sql-copy.html#SQL-COPY-FILE-FORMATS" title="Formats de fichiers">Formats de fichiers</a> ci-dessous pour les détails.
     </p></dd><dt><span class="term"><code class="literal">FREEZE</code></span></dt><dd><p>
      Demande la copie des données dans des lignes déjà gelées (donc dans le même
      état qu'après un <code class="command">VACUUM FREEZE</code>). Ceci est une option de
      performance pour un chargement initial des données. Les lignes seront
      gelées seulement si la table en cours de chargement a été créée ou
      tronquée dans la même sous-transaction, qu'il n'y a pas de curseurs ouverts
      ou d'anciennes images de la base de données détenus par cette transaction.
      Il n'est actuellement pas possible de réaliser un <code class="command">COPY FREEZE</code>
      sur une table partitionnée ou une table distante.
      Cette option est seulement autorisée avec <code class="command">COPY FROM</code>.
     </p><p>
      Notez que toutes les autres sessions seront immédiatement capables de voir
      les données une fois qu'elles auront été chargées. Ceci viole les règles
      habituelles de la visibilité d'après MVCC. Les utilisateurs intéressées
      par cette option doivent être conscients des problèmes potentiels que cela
      peut poser.
     </p></dd><dt><span class="term"><code class="literal">DELIMITER</code></span></dt><dd><p>
      Spécifie le caractère qui sépare les colonnes sur chaque ligne du
      fichier. La valeur par défaut est une tabulation dans le format texte et
      une virgule dans le format <code class="literal">CSV</code>. Il doit être un
      seul caractère sur un seul octet. Cette option n'est pas autorisée lors
      de l'utilisation du format <code class="literal">binary</code>.
     </p></dd><dt><span class="term"><code class="literal">NULL</code></span></dt><dd><p>
      Spécifie la chaîne qui représente une valeur NULL. La valeur par défaut
      est <code class="literal">\N</code> (antislash-N) dans le format texte et une
      chaîne vide sans guillemets dans le format <code class="literal">CSV</code>. Vous
      pouvez préférer une chaîne vide même dans le format texte pour les cas
      où vous ne voulez pas distinguer les valeurs NULL des chaînes vides.
      Cette option n'est pas autorisée lors de l'utilisation du format
      <code class="literal">binary</code>.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Lors de l'utilisation de <code class="command">COPY FROM</code>, tout élément de données
       qui correspond à cette chaîne est stocké comme valeur NULL. Il est donc utile
       de s'assurer que c'est la même chaîne que celle précisée pour le
       <code class="command">COPY TO</code> qui est utilisée.
      </p></div></dd><dt><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
      Indique la chaîne représentant une valeur par défaut. Chaque fois que la
      chaîne est trouvée dans le fichier en entrée, la valeur par défaut de la
      colonne correspondante sera utilisée. Cette option est seulement autorisée
      dans <code class="command">COPY FROM</code> et uniquement quand le format
      <code class="literal">binary</code> n'est pas utilisé.
     </p></dd><dt><span class="term"><code class="literal">HEADER</code></span></dt><dd><p>
      Le fichier contient une ligne d'en-tête avec les noms de chaque colonne.
      En sortie, la première ligne contient les noms de colonne de la table. En
      entrée, la première ligne est ignorée quand cette option vaut
      <code class="literal">true</code> (ou une valeur booléenne équivalente).  Si cette
      option vaut <code class="literal">MATCH</code>, le nombre et les noms des colonnes
      de la ligne d'en-tête doivent correspondre aux noms des colonnes de la
      table, dans l'ordre. Dans le cas contre, une erreur est renvoyée. Cette
      option n'est pas autorisée avec le format <code class="literal">binary</code>.
      L'option <code class="literal">MATCH</code> est uniquement valide pour les commandes
      <code class="command">COPY FROM</code>.
     </p></dd><dt><span class="term"><code class="literal">QUOTE</code></span></dt><dd><p>
      Spécifie le caractère guillemet à utiliser lorsqu'une valeur doit être
      entre guillemets. Par défaut, il s'agit du guillemet double. Cela doit
      de toute façon être un seul caractère sur un seul octet. Cette option
      n'est autorisée que lors de l'utilisation du format
      <code class="literal">CSV</code>.
     </p></dd><dt><span class="term"><code class="literal">ESCAPE</code></span></dt><dd><p>
      Spécifie le caractère qui doit apparaître avant un caractère de données
      qui correspond à la valeur <code class="literal">QUOTE</code>. La valeur par
      défaut est la même que la valeur <code class="literal">QUOTE</code> (du coup,
      le caractère guillemet est doublé s'il apparaît dans les données). Cela
      doit être un seul caractère codé en un seul octet. Cette option n'est
      autorisée que lors de l'utilisation du format <code class="literal">CSV</code>.
     </p></dd><dt><span class="term"><code class="literal">FORCE_QUOTE</code></span></dt><dd><p>
      Force l'utilisation des guillemets pour toutes les valeurs non
      <code class="literal">NULL</code> dans chaque colonne spécifiée. La sortie
      <code class="literal">NULL</code> n'est jamais entre guillemets. Si
      <code class="literal">*</code> est indiqué, les valeurs non <code class="literal">NULL</code>
      seront entre guillemets pour toutes les colonnes. Cette option est
      seulement autorisée avec <code class="command">COPY TO</code> et seulement quand
      le format <code class="literal">CSV</code> est utilisé.
     </p></dd><dt><span class="term"><code class="literal">FORCE_NOT_NULL</code></span></dt><dd><p>
      Ne fait pas correspondre les valeurs des colonnes spécifiées avec la
      chaîne nulle. Dans le cas par défaut où la chaîne nulle est vide, cela
      signifie que les valeurs vides seront lues comme des chaînes de longueur
      nulle plutôt que comme des NULL, même si elles ne sont pas entre
      guillemets.
      Si <code class="literal">*</code> est indiqué, l'option sera appliquée à toutes
      les colonnes.
      Cette option est seulement autorisée avec <code class="command">COPY
      FROM</code> et seulement quand le format <code class="literal">CSV</code> est
      utilisé.
     </p></dd><dt><span class="term"><code class="literal">FORCE_NULL</code></span></dt><dd><p>
      Essaie d'établir une correspondance entre les valeurs des colonnes
      spécifiées avec la chaîne NULL, même si elle est entre guillemets.
      Si une correspondance est trouvée, configure la valeur à
      <code class="literal">NULL</code>. Dans le cas par défaut où la chaîne NULL est
      vide, cela convertit une chaîne vide entre guillemets en valeur
      NULL.
      Si <code class="literal">*</code> est indiqué, l'option sera appliquée à toutes
      les colonnes.
      Cette option est uniquement autorisée avec <code class="command">COPY
      FROM</code>, et seulement avec le format <code class="literal">CSV</code>.
     </p></dd><dt><span class="term"><code class="literal">ON_ERROR</code></span></dt><dd><p>
      Indique comment se comporter quand une erreur est rencontrée lors de la
      conversion de la valeur en entrée d'une colonne en son type de données.
      Une valeur <code class="literal">stop</code> pour <em class="replaceable"><code>error_action</code></em> provoque l'échec de la
      commande alors qu'une valeur <code class="literal">ignore</code> ignore la ligne
      en entrée et continue avec la suivante. La valeur par défaut est
      <code class="literal">stop</code>.
     </p><p>
      L'option <code class="literal">ignore</code> est seulement applicable pour
      <code class="command">COPY FROM</code> quand le <code class="literal">FORMAT</code> est
      <code class="literal">text</code> ou <code class="literal">csv</code>.
     </p><p>
      Un message <code class="literal">NOTICE</code> contenant le nombre de lignes ignorées est émis à la fin de <code class="command">COPY FROM</code> si au
      moins une ligne a été ignorée. Quand l'option
      <code class="literal">LOG_VERBOSITY</code> est configurée à
      <code class="literal">verbose</code>, un message <code class="literal">NOTICE</code>
      contenant la ligne du fichier d'entrée et le nom de la colonne dont la
      conversion a échoué, est émis pour chaque ligne en erreur.
      Quand c'est configuré à <code class="literal">silent</code>, aucun message n'est émis
      sur les lignes ignorées.
     </p></dd><dt><span class="term"><code class="literal">REJECT_LIMIT</code></span></dt><dd><p>
      Indique le nombre maximum d'erreurs tolérées lors de la conversion d'une
      valeur en entrée d'une colonne en son type de données, quand
      <code class="literal">ON_ERROR</code> est configuré à <code class="literal">ignore</code>. Si
      l'entrée cause plus d'erreurs que la valeur indiquée, la commande
      <code class="command">COPY</code> échoue, même quand <code class="literal">ON_ERROR</code> est
      configuré à <code class="literal">ignore</code>. Cette clause doit être utilisée avec
      <code class="literal">ON_ERROR</code>=<code class="literal">ignore</code> et <em class="replaceable"><code>maxerror</code></em> doit être une donnée de type
      <code class="type">bigint</code> et de valeur positive. Si non indiqué,
      <code class="literal">ON_ERROR</code>=<code class="literal">ignore</code> permet un nombre
      illimité d'erreurs, signifiant que <code class="command">COPY</code> ignorera toutes
      les données erronées.
     </p></dd><dt><span class="term"><code class="literal">ENCODING</code></span></dt><dd><p>
      Spécifie que le fichier est dans l'encodage <em class="replaceable"><code>nom_encodage</code></em>. Si cette option est omise,
      l'encodage client par défaut est utilisé. Voir la partie Notes ci-dessous
      pour plus de détails.
     </p></dd><dt><span class="term"><code class="literal">LOG_VERBOSITY</code></span></dt><dd><p>
      Indique le nombre de messages émis par une commande
      <code class="command">COPY</code> : <code class="literal">default</code>,
      <code class="literal">verbose</code> ou <code class="literal">silent</code>. Si
      <code class="literal">verbose</code> est indiqué, les messages supplémentaires sont
      émis lors du traitement. <code class="literal">silent</code> supprime les messages de
      niveau <code class="literal">verbose</code> et <code class="literal">default</code>.
     </p><p>
      Ceci est fréquemment utilisé avec la commande <code class="command">COPY
      FROM</code> quand l'option <code class="literal">ON_ERROR</code> est configuré
      à <code class="literal">ignore</code>.
      </p></dd><dt><span class="term"><code class="literal">WHERE</code></span></dt><dd><p>
      La clause optionnelle <code class="literal">WHERE</code> a la forme générale
      </p><pre class="synopsis">
WHERE <em class="replaceable"><code>condition</code></em>
      </pre><p>
      La <em class="replaceable"><code>condition</code></em> where est
      une expression qui, évaluée ramènera un résultat de type <code class="type">booléen</code>.
      Toutes les lignes qui ne valident pas la condition ne seront
      pas insérées dans la table.
      On considère qu'une ligne qui valide la condition est une ligne qui renvoie
      true lorsque la valeur réelle dans la table est comparée avec la condition.
     </p><p>
      Pour le moment, les sous-requêtes et les colonnes générées ne sont pas
      autorisées dans l'expression du <code class="literal">WHERE</code>, et l'évaluation
      ne verra pas les changements réalisés par la commande
      <code class="command">COPY</code> elle même. (Cela a son importance lorsque
      l'expression utilisée contient des appels à des fonctions
      <code class="literal">VOLATILE</code>)
     </p></dd></dl></div></div>

## Affichage { id="id-1.9.3.55.7" }

<div class="pgContent"><p>
   En cas de succès, une commande <code class="command">COPY</code> renvoie une balise
   de la forme
   </p><pre class="screen">
COPY <em class="replaceable"><code>nombre</code></em>
   </pre><p>
   Le <em class="replaceable"><code>nombre</code></em> correspond au nombre
   de lignes copiées.
  </p><div class="note"><h3 class="title">Note</h3><p>
    <span class="application">psql</span> affichera cette balise de commande seulement
    si la commande n'est pas <code class="literal">COPY ... TO STDOUT</code> ou son équivalent
    sous <span class="application">psql</span> (la méta-commande
    <code class="literal">\copy ... to stdout</code>). Ceci a pour but d'empêcher toute
    confusion entre la balise de commande et les données affichées.
   </p></div></div>

## Notes { id="id-1.9.3.55.8" }

<div class="pgContent"><p>
   <code class="command">COPY TO</code> peut être utilisé avec des tables simples et
   peuplés les vues matérialisées. Par exemple, <code class="literal">COPY <em class="replaceable"><code>table</code></em> TO</code> copie les mêmes lignes que
   <code class="literal">SELECT * FROM ONLY <em class="replaceable"><code>table</code></em></code>. Néanmoins, il n'accepte pas
   directement les autres types de relations, tels que les tables partitionnées,
   les tables enfants (héritage) ou les vues. Pour copier toutes les lignes de
   ces relations, utilisez <code class="literal">COPY (SELECT * FROM <em class="replaceable"><code>table</code></em>) TO</code>.
  </p><p>
   <code class="command">COPY FROM</code> peut être utilisée avec une table standard et
   avec des vues ayant des triggers <code class="literal">INSTEAD OF INSERT</code>.
  </p><p>
   Le droit SELECT est requis sur la table dont les valeurs sont
   lues par <code class="command">COPY TO</code> et le droit INSERT sur la table dont les
   valeurs sont insérées par <code class="command">COPY FROM</code>. Il est suffisant
   d'avoir des droits sur les colonnes listées dans la commande.
  </p><p>
   Si la sécurité de niveau ligne est activée pour la table, les politiques
   <code class="command">SELECT</code> associées seront exécutées pour les instructions
   <code class="literal">COPY <em class="replaceable"><code>table</code></em>
    TO</code>. Actuellement, <code class="command">COPY FROM</code> n'est pas supporté
   pour les tables ayant une sécurité au niveau ligne. Utilisez les
   instructions <code class="command">INSERT</code> équivalentes à la place.
  </p><p>
   Les fichiers nommés dans une commande <code class="command">COPY</code> sont lus ou
   écrits directement par le serveur, non par l'application cliente. De ce
   fait, la machine hébergeant le serveur de bases de données doit les héberger
   ou pouvoir y accéder. L'utilisateur <span class="productname">PostgreSQL</span>
   (l'identifiant de l'utilisateur qui exécute le serveur), et non pas le
   client, doit pouvoir y accéder et les lire ou les modifier. De la même
   façon, la commande qui utilise <code class="literal">PROGRAM</code> est exécutée
   directement par le serveur, et non pas par l'application cliente. Elle doit
   être exécutable par l'utilisateur <span class="productname">PostgreSQL</span>.
   L'utilisation de <code class="command">COPY</code> avec un fichier n'est autorisé
   qu'aux superutilisateurs de la base de données ou aux utilisateurs membres
   des rôles <code class="literal">pg_read_server_files</code>,
   <code class="literal">pg_write_server_files</code> ou
   <code class="literal">pg_execute_server_program</code> car <code class="command">COPY</code>
   autorise la lecture et l'écriture de tout fichier accessible au serveur.
  </p><p>
   Il ne faut pas confondre <code class="command">COPY</code> et l'instruction
   <code class="command"><a class="link" href="app-psql.html#APP-PSQL-META-COMMANDS-COPY">\copy</a></code>
   de <span class="application">psql</span>.
   <code class="command">\copy</code> appelle <code class="command">COPY FROM STDIN</code> ou
   <code class="command">COPY TO STDOUT</code>, puis lit/stocke les données dans un
   fichier accessible au client <span class="application">psql</span>.
   L'accès au fichier et les droits d'accès dépendent alors du client et non du
   serveur.
  </p><p>
   Il est recommandé que le chemin absolu du fichier utilisé dans
   <code class="command">COPY</code> soit toujours précisé. Ceci
   est assuré par le serveur dans le cas d'un <code class="command">COPY TO</code>
   mais, pour les <code class="command">COPY FROM</code>, il est possible de
   lire un fichier spécifié par un chemin relatif. Le chemin est
   interprété relativement au répertoire de travail du processus serveur
   (habituellement dans le répertoire des données), pas par rapport au répertoire
   de travail du client.
  </p><p>
   Exécuter une commande avec <code class="literal">PROGRAM</code> peut être restreint
   par des mécanismes de contrôle d'accès du système d'exploitation, comme
   par exemple SELinux.
  </p><p>
   <code class="command">COPY FROM</code> appelle tous les triggers et
   contraintes de vérification sur la table de destination, mais pas les
   règles.
  </p><p>
   Pour les colonnes d'identité, la commande <code class="command">COPY FROM</code>
   écrira toujours les valeurs des colonnes fournies dans les données en
   entrée, comme l'option <code class="command">INSERT</code> pour <code class="literal">OVERRIDING SYSTEM
    VALUE</code>.
  </p><p>
   L'entrée et la sortie de <code class="command">COPY</code> sont sensibles à
   <code class="varname">datestyle</code>. Pour assurer la portabilité vers
   d'autres installations de <span class="productname">PostgreSQL</span> qui
   éventuellement utilisent des paramétrages <code class="varname">datestyle</code>
   différents de ceux par défaut, il est préférable de configurer
   <code class="varname">datestyle</code> en <code class="literal">ISO</code> avant d'utiliser
   <code class="command">COPY TO</code>. Éviter d'exporter les données avec le
   <code class="varname">IntervalStyle</code> configuré à <code class="literal">sql_standard</code>
   est aussi une bonne idée car les valeurs négatives d'intervalles pourraient
   être mal interprétées par un serveur qui a une autre configuration pour
   <code class="varname">IntervalStyle</code>.
  </p><p>
   Les données en entrée sont interprétées suivant la clause
   <code class="literal">ENCODING</code> ou suivant l'encodage actuel du
   client. Les données en sortie sont codées suivant la clause
   <code class="literal">ENCODING</code> ou suivant l'encodage actuel du
   client. Ceci est valable même si les données ne passent pas par le client,
   c'est-à-dire si elles sont lues et écrites directement sur un fichier du
   serveur.
  </p><p>
   La commande <code class="command">COPY FROM</code> insère physiquement les lignes
   en entrée dans la table au fur et à mesure de sa progression. Si la
   commande échoue, ces lignes sont laissées dans un état supprimées ;
   ces lignes ne sont pas visibles mais occupent néanmoins de la place sur
   le disque. Cela pourrait finir par perdre un espace disque considérable
   si l'échec survenait tard dans une grosse opération de copie.
   <code class="command">VACUUM</code> devrait être utilisé pour récupérer l'espace.
  </p><p>
   <code class="literal">FORCE_NULL</code> et <code class="literal">FORCE_NOT_NULL</code> peuvent
   être utilisés simultanément sur la même colonne. Cela a pour résultat la
   conversion des chaînes NULL entre guillemets en valeurs NULL et la
   conversion de chaînes NULL sans guillemets en chaînes vides.
  </p><p>
   Les données en entrée sont interprétées suivant l'encodage actuel du
   client et les données en sortie sont encodées suivant l'encodage client
   même si les données ne passent pas par le client mais sont lues à partir
   d'un fichier ou écrites dans un fichier.
  </p></div>

## Formats de fichiers { id="SQL-COPY-FILE-FORMATS" }

### Format texte { id="SQL-COPY-TEXT-FORMAT" }

<div class="pgContent"><p>
    Quand le format <code class="literal">text</code> est utilisé, les données sont lues
    ou écrites dans un
    fichier texte, chaque ligne correspondant à une ligne de la table. Les colonnes
    sont séparées, dans une ligne, par le caractère de délimitation. Les valeurs
    des colonnes sont des chaînes, engendrées par la fonction de sortie ou utilisables
    par celle d'entrée, correspondant au type de données des attributs. La chaîne
    de spécification des valeurs NULL est utilisée en lieu et place des valeurs nulles.
    <code class="command">COPY FROM</code> lève une erreur si une ligne du fichier ne contient
    pas le nombre de colonnes attendues.
   </p><p>
    La fin des données peut être représentée par une ligne ne contenant qu'un
    antislash et un point (<code class="literal">\.</code>). Ce marqueur de fin de données
    n'est pas nécessaire lors de la lecture d'un fichier, la fin du fichier
    tenant ce rôle ; dans ce contexte, cette provision existe seulement pour
    la compatibilité ascendante. Néanmoins, <span class="application">psql</span>
    utilise <code class="literal">\.</code> pour terminer une opération <code class="literal">COPY FROM
    STDIN</code> (c'est-à-dire que la lecture de données en ligne pour
    <code class="command">COPY</code> dans un script SQL). Dans ce contexte, la règle a
    besoin d'être capable de terminer l'opération avant la fin du script.
   </p><p>
    Les caractères antislash (<code class="literal">\</code>) peuvent être utilisés dans les
    données de <code class="command">COPY</code> pour échapper les caractères qui,
    sans cela, seraient considérés comme des délimiteurs de ligne ou de
    colonne. Les caractères suivants, en particulier, <span class="emphasis"><em>doivent</em></span> être
    précédés d'un antislash s'ils apparaissent dans la
    valeur d'une colonne : l'antislash lui-même, le saut de ligne, le retour
    chariot et le délimiteur courant.
   </p><p>
    La chaîne NULL spécifiée est envoyée par <code class="command">COPY TO</code> sans
    ajout d'antislash ; au contraire, <code class="command">COPY FROM</code>
    teste l'entrée au regard de la chaîne NULL avant la suppression des antislash.
    Ainsi, une chaîne NULL telle que <code class="literal">\N</code> ne peut pas être
    confondue avec la valeur de donnée réelle <code class="literal">\N</code>
    (représentée dans ce cas par <code class="literal">\\N</code>).
   </p><p>
    Les séquences spéciales suivantes sont reconnues par <code class="command">COPY FROM</code> :

    </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Séquence</th><th>Représente</th></tr></thead><tbody><tr><td><code class="literal">\b</code></td><td>Retour arrière (<span class="foreignphrase"><em class="foreignphrase">backspace</em></span>) (ASCII 8)</td></tr><tr><td><code class="literal">\f</code></td><td>Retour chariot (ASCII 12)</td></tr><tr><td><code class="literal">\n</code></td><td>Nouvelle ligne (ASCII 10)</td></tr><tr><td><code class="literal">\r</code></td><td>Retour chariot (ASCII 13)</td></tr><tr><td><code class="literal">\t</code></td><td>Tabulation (ASCII 9)</td></tr><tr><td><code class="literal">\v</code></td><td>Tabulation verticale (ASCII 11)</td></tr><tr><td><code class="literal">\</code><em class="replaceable"><code>chiffres</code></em></td><td>Antislash suivi d'un à trois chiffres en octal représente
         l'octet qui possède ce code numérique</td></tr><tr><td><code class="literal">\x</code><em class="replaceable"><code>digits</code></em></td><td>Antislash <code class="literal">x</code> suivi d'un ou deux chiffres hexadécimaux
         représente l'octet qui possède ce code numérique</td></tr></tbody></table></div><p>

    Actuellement, <code class="command">COPY TO</code> n'émet pas de séquence
    octale ou hexadécimale mais utilise les autres séquences listées
    ci-dessus pour les caractères de contrôle.
   </p><p>
    Tout autre caractère précédé d'un antislash se représente lui-même.
    Cependant, il faut faire attention à ne pas ajouter d'antislash
    qui ne soit pas absolument nécessaire afin d'éviter le risque
    d'obtenir accidentellement une correspondance avec
    le marqueur de fin de données (<code class="literal">\.</code>) ou la chaîne NULL
    (<code class="literal">\N</code> par défaut) ; ces chaînes sont reconnues avant tout
    traitement des antislashs.
   </p><p>
    Il est fortement recommandé que les applications qui engendrent des
    données <code class="command">COPY</code> convertissent les données de nouvelle ligne
    et de retour chariot par les séquences respectives <code class="literal">\n</code> et <code class="literal">\r</code>.
    A l'heure actuelle, il est possible de représenter un retour chariot par
    un antislash et un retour chariot, et une nouvelle ligne par un antislash
    et une nouvelle ligne. Cependant, il n'est pas certain que ces représentations
    soient encore acceptées dans les prochaines versions. Celles-ci sont, de plus,
    extrêmement sensibles à la corruption si le fichier de <code class="command">COPY</code>
    est transféré sur d'autres plateformes (d'un Unix vers un Windows ou inversement, par exemple).
   </p><p>
    Toutes les séquences avec antislash sont interprétées après la conversion
    d'encodage. Les octets indiquées avec des séquences octales ou
    hexadécimales doivent former des caractères valides dans l'encodage de la
    base.
   </p><p>
    <code class="command">COPY TO</code> termine chaque ligne par une
    nouvelle ligne de style Unix (<span class="quote">« <span class="quote"><code class="literal">\n</code></span> »</span>). Les serveurs
    fonctionnant sous Microsoft Windows engendrent un retour chariot/nouvelle ligne
    (<span class="quote">« <span class="quote"><code class="literal">\r\n</code></span> »</span>), mais uniquement lorsque
    les données engendrées par <code class="command">COPY</code> sont envoyées dans un
    fichier sur le serveur.
    Pour des raisons de cohérence entre les
    plateformes, <code class="command">COPY TO STDOUT</code> envoie toujours
    <span class="quote">« <span class="quote"><code class="literal">\n</code></span> »</span> quelque soit la plateforme du serveur.
    <code class="command">COPY FROM</code> sait gérer les lignes terminant par une nouvelle
    ligne, un retour chariot ou un retour chariot suivi d'une nouvelle ligne.
    Afin de réduire les risques d'erreurs engendrées par des nouvelles lignes
    ou des retours chariot non précédés d'antislash, considéré de fait comme
    des données, <code class="command">COPY FROM</code> émet un avertissement si les
    fins de lignes ne sont pas toutes identiques.
   </p></div>

### Format CSV { id="SQL-COPY-CSV-FORMAT" }

<div class="pgContent"><p>
    Ce format est utilisé pour importer et exporter des données au format
    de fichier <code class="literal">CSV</code> (acronyme de
    <span class="foreignphrase"><em class="foreignphrase">Comma Separated Value</em></span>, littéralement
    valeurs séparées par des virgules). Ce format est utilisé par un grand nombre de
    programmes, tels les tableurs. À la place des règles d'échappement utilisées par le format
    texte standard de <span class="productname">PostgreSQL</span>, il produit et
    reconnaît le mécanisme d'échappement habituel de <code class="literal">CSV</code>.
   </p><p>
    Les valeurs de chaque enregistrement sont séparées par le caractère
    <code class="literal">DELIMITER</code>. Si la valeur contient ce caractère, le caractère
    <code class="literal">QUOTE</code>, la chaîne <code class="literal">NULL</code>, un retour chariot
    ou un saut de ligne, la valeur complète est préfixée et suffixée
    par le caractère <code class="literal">QUOTE</code>. De plus, toute occurrence du caractère
    <code class="literal">QUOTE</code> ou du caractère <code class="literal">ESCAPE</code> est précédée du
    caractère d'échappement. <code class="literal">FORCE QUOTE</code> peut également être utilisé
    pour forcer les guillemets lors de l'affichage de valeur non-NULL dans
    des colonnes spécifiques.
   </p><p>
    Le format <code class="literal">CSV</code> n'a pas de façon standard de distinguer
    une valeur <code class="literal">NULL</code> d'une chaîne vide. La commande <code class="command">COPY</code>
    de <span class="productname">PostgreSQL</span> gère cela avec les guillemets. Un
    <code class="literal">NULL</code> est affiché suivant le paramètre <code class="literal">NULL</code>
    et n'est pas entre guillemets, alors qu'une valeur non <code class="literal">NULL</code>
    correspondant au paramètre <code class="literal">NULL</code> est entre guillemets. Par
    exemple, avec la configuration par défaut, un <code class="literal">NULL</code> est
    écrit avec la chaîne vide sans guillemets alors qu'une chaîne vide est écrit
    avec des guillemets doubles (<code class="literal">""</code>). La lecture des valeurs
    suit des règles similaires. Vous pouvez utiliser <code class="literal">FORCE NOT
     NULL</code> pour empêcher les comparaisons d'entrée <code class="literal">NULL</code>
    pour des colonnes spécifiques. Vous pouvez aussi utiliser
    <code class="literal">FORCE_NULL</code> pour convertir des valeurs de chaînes NULL
    entre guillemets en <code class="literal">NULL</code>.
   </p><p>
    Comme l'antislash n'est pas un caractère spécial dans le format
    <code class="literal">CSV</code>. le marqueur de fin de données utilisé dans le mode
    texte (<code class="literal">\.</code>) n'est habituellement pas traité spécialement
    lors de la lecture de données <code class="literal">CSV</code>. Une exception est que
    <span class="application">psql</span> terminera une opération <code class="literal">COPY FROM
    STDIN</code> (c'est-à-dire lire les données en ligne d'un
    <code class="command">COPY</code> dans un script SQL) à la ligne contenant seulement
    <code class="literal">\.</code>, quand ce soit dans le mode texte ou
    <code class="literal">CSV</code>.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les versions de <span class="productname">PostgreSQL</span> antérieures à la
     version 18 reconnaissent toujours <code class="literal">\.</code> sans guillement
     comme un marqueur de fin de données, même lors de la lecture d'un fichier
     séparé. Pour la compatibilité avec des versions antérieures, <code class="command">COPY
     TO</code> mettra entre guillemets <code class="literal">\.</code> quand il est
     seul sur une ligne, même si ce n'est plus nécessaire.
    </p></div><div class="note"><h3 class="title">Note</h3><p>
    De ce fait, le marqueur de fin de données, <code class="literal">\.</code>, peut apparaître
    dans les donnée. Afin d'éviter toute mauvaise interprétation, une valeur <code class="literal">\.</code>
    qui apparaît seule sur une ligne est automatiquement placée
    entre guillemets en sortie. En entrée, si elle est entre guillemets, elle
    n'est pas interprétée comme un marqueur de fin de données.
    Lors du chargement d'un fichier qui ne contient qu'une colonne, dont les valeurs ne sont pas placées entre
    guillemets, créé par une autre application, qui contient une valeur
    <code class="literal">\.</code>, il est nécessaire de placer cette valeur entre guillemets.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
     Dans le format <code class="literal">CSV</code>, tous les caractères sont significatifs.
     Une valeur entre guillemets entourée d'espaces ou de tout
     autre caractère différent de <code class="literal">DELIMITER</code> inclut ces caractères.
     Cela peut être source d'erreurs en cas d'import de données à partir d'un système
     qui complète les lignes <code class="literal">CSV</code> avec des espaces fines pour
     atteindre une longueur fixée. Dans ce cas, il est nécessaire de pré-traiter
     le fichier <code class="literal">CSV</code> afin de supprimer les espaces de complètement
     avant d'insérer les données dans <span class="productname">PostgreSQL</span>.
    </p></div><div class="note"><h3 class="title">Note</h3><p>
     Le format <code class="literal">CSV</code> sait reconnaître et produire des fichiers
     <code class="literal">CSV</code> dont les valeurs entre
     guillemets contiennent des retours chariot et des sauts de ligne. De ce fait,
     les fichiers ne contiennent pas strictement une ligne par ligne de table comme
     les fichiers du format texte.
    </p></div><div class="note"><h3 class="title">Note</h3><p>
     Beaucoup de programmes produisent des fichiers <code class="literal">CSV</code>
     étranges et parfois pervers ;
     le format de fichier est donc plus une convention qu'un standard.
     Il est alors possible de rencontrer des fichiers que ce mécanisme ne sait
     pas importer. De plus, <code class="command">COPY</code> peut produire des fichiers
     inutilisables par d'autres programmes.
    </p></div></div>

### Format binaire { id="SQL-COPY-BINARY-FORMAT" }

<div class="pgContent"><p>
    Le format <code class="literal">binary</code> fait que toutes les données sont
    stockées/lues au format binaire plutôt que texte. Il est un peu plus
    rapide que les formats texte et <code class="literal">CSV</code> mais un fichier au
    format binaire est moins portable suivant les architectures des machines
    et les versions de <span class="productname">PostgreSQL</span>. De plus, le
    format binaire est très spécifique au type des données ; par exemple,
    un export de données binaires d'une colonne <code class="type">smallint</code> ne
    pourra pas être importé dans une colonne <code class="type">integer</code>, même si
    cela aurait fonctionné dans le format texte.
   </p><p>
    Le format de fichier <code class="literal">binary</code> consiste en un en-tête de
    fichier, zéro ou plusieurs lignes contenant les données de la ligne et
    un bas-de-page du fichier. Les en-têtes et les données sont dans l'ordre
    réseau des octets.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les versions de <span class="productname">PostgreSQL</span> antérieures à la
     7.4 utilisaient un format de fichier binaire différent.
    </p></div></div>

#### Entête du fichier { id="id-1.9.3.55.9.4.5" }

<div class="pgContent"><p>
     L'en-tête du fichier est constitutée de 15 octets de champs fixes, suivis par une
     aire d'extension de l'en-tête de longueur variable. Les champs fixes
     sont :

     </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Signature</span></dt><dd><p>
         séquence de 11 octets <code class="literal">PGCOPY\n\377\r\n\0</code>  -- 
         l'octet zéro est une partie obligatoire de la signature. La signature est
         conçue pour permettre une identification aisée des fichiers qui ont été
         détériorés par un transfert non respectueux des huit bits. Cette
         signature est modifiée par les filtres de traduction de fin de ligne,
         la suppression des octets zéro, la suppression des bits de poids forts ou
         la modification de la parité.
        </p></dd><dt><span class="term">Champs de commutateurs</span></dt><dd><p>
         masque entier de 32 bits décrivant les aspects importants du format de
         fichier. Les bits sont numérotés de 0 (<acronym class="acronym">LSB</acronym>,
         ou <span class="foreignphrase"><em class="foreignphrase">Least Significant Bit</em></span>, bit de poids faible) à 31
         (<acronym class="acronym">MSB</acronym>, ou <span class="foreignphrase"><em class="foreignphrase">Most Significant Bit</em></span>, bit de poids fort).
         Ce champ est stocké dans l'ordre réseau des octets
         (l'octet le plus significatif en premier), comme le sont tous
         les champs entier utilisés dans le format de fichier. Les bits 16 à 31
         sont réservés aux problèmes critiques de format de
         fichier ; tout lecteur devrait annuler l'opération s'il trouve un bit
         inattendu dans cet ensemble. Les bits 0 à 15 sont réservés pour signaler
         les problèmes de compatibilité de formats ; un lecteur devrait
         simplement ignorer les bits inattendus dans cet ensemble. Actuellement,
         seul un bit est défini, le reste doit être à zéro :
         </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Bit 16</span></dt><dd><p>
             si 1, les OID sont inclus dans la donnée ; si 0, non. Les colonnes système OID
             ne sont plus supportées dans <span class="productname">PostgreSQL</span> mais
             le format contient toujours l'indicateur.
            </p></dd></dl></div><p>
        </p></dd><dt><span class="term">Longueur de l'aire d'extension de l'en-tête</span></dt><dd><p>
         entier sur 32 bits, longueur en octets du reste de l'en-tête, octets de
         stockage de la longueur non-compris. À l'heure actuelle ce champ vaut zéro. La première ligne
         suit immédiatement. De futures modifications du format pourraient
         permettre la présence de données supplémentaires dans l'en-tête. Tout
         lecteur devrait ignorer silencieusement toute donnée de l'extension de
         l'en-tête qu'il ne saurait pas traiter.
        </p></dd></dl></div><p>
    </p><p>
     L'aire d'extension de l'en-tête est prévue pour contenir une séquence de morceaux
     s'auto-identifiant. Le champ de commutateurs n'a pas pour but
     d'indiquer aux lecteurs ce qui se trouve dans l'aire d'extension. La
     conception spécifique du contenu de l'extension de l'en-tête est pour
     une prochaine version.
    </p><p>
     Cette conception permet l'ajout d'en-têtes compatible (ajout de
     morceaux d'extension d'en-tête, ou initialisation des octets commutateurs de poids faible)
     et les modifications non compatibles (initialisation des octets commutateurs de
     poids fort pour signaler de telles modifications, et ajout des données de support dans
     l'aire d'extension si nécessaire).
    </p></div>

#### Tuples { id="id-1.9.3.55.9.4.6" }

<div class="pgContent"><p>
     Chaque tuple débute par un compteur, entier codé sur 16 bits, représentant le nombre de champs
     du tuple. (Actuellement, tous les tuples d'une table ont le même compteur,
     mais il est probable que cela ne soit pas toujours le cas.) On trouve ensuite,
     répété pour chaque champ du tuple, un mot de 32 bits annonçant le nombre
     d'octets de stockage de la donnée qui suivent. (Ce mot n'inclut pas
     sa longueur propre et peut donc être nul.) -1, cas spécial, indique une
     valeur de champ NULL. Dans ce cas, aucun octet de valeur ne suit.
    </p><p>
     Il n'y a ni complètement d'alignement ni toute autre donnée supplémentaire
     entre les champs.
    </p><p>
     Actuellement, toutes les valeurs d'un fichier d'un format binaire sont
     supposées être dans un format binaire (code de format).
     Il est probable qu'une extension future ajoute un champ d'en-tête
     autorisant la spécification de codes de format par colonne.
    </p><p>
     La consultation du code source de <span class="productname">PostgreSQL</span>, et en
     particulier les fonctions <code class="function">*send</code> et <code class="function">*recv</code>
     associées à chaque type de données de la colonne,
     permet de déterminer le format binaire approprié à la donnée réelle.
     Ces fonctions se situent dans le répertoire <code class="filename">src/backend/utils/adt/</code> des
     sources.
    </p><p>
     Lorsque les OID sont inclus dans le fichier, le champ OID suit immédiatement
     le compteur de champ. C'est un champ normal, à ceci près qu'il n'est pas
     inclus dans le compteur. Notez que les colonnes système OID ne sont pas
     supportées dans la version courante de <span class="productname">PostgreSQL</span>.
    </p></div>

#### Queue du fichier { id="id-1.9.3.55.9.4.7" }

<div class="pgContent"><p>
     La fin du fichier consiste en un entier sur 16 bits contenant -1. Cela permet
     de le
     distinguer aisément du compteur de champs d'un tuple.
    </p><p>
     Il est souhaitable que le lecteur rapporte une erreur si le mot compteur de champ ne vaut
     ni -1 ni le nombre attendu de colonnes. Cela assure une vérification
     supplémentaire d'une éventuelle désynchronisation d'avec les
     données.
    </p></div>

## Exemples { id="id-1.9.3.55.10" }

<div class="pgContent"><p>
   Copier une table vers le client en utilisant la barre
   verticale (<code class="literal">|</code>) comme délimiteur de champ :
   </p></div>

```sql
COPY pays TO STDOUT (DELIMITER '|');
   
```

<div class="pgContent"><p>
  </p><p>
   Copier des données d'un fichier vers la table <code class="literal">pays</code> :
   </p></div>

```sql
COPY pays FROM '/usr1/proj/bray/sql/pays_donnees';
   
```

<div class="pgContent"><p>
  </p><p>
   Pour copier dans un fichier les pays dont le nom commence par 'A' :
   </p></div>

```sql
COPY (SELECT * FROM pays WHERE nom_pays LIKE 'A%') TO '/usr1/proj/bray/sql/une_liste_de_pays.copy';
   
```

<div class="pgContent"><p>
  </p><p>
   Pour copier dans un fichier compressé, vous pouvez envoyer la sortie à un
   programme de compression externe :
   </p></div>

```sql
COPY pays TO PROGRAM 'gzip > /usr1/proj/bray/sql/donnees_pays.gz';
   
```

<div class="pgContent"><p>
  </p><p>
   Exemple de données convenables pour une copie vers une table depuis
   <code class="literal">STDIN</code> :
   </p><pre class="programlisting">AF      AFGHANISTAN
AL      ALBANIE
DZ      ALGERIE
ZM      ZAMBIE
ZW      ZIMBABWE
   </pre><p>
   L'espace sur chaque ligne est en fait un caractère de
   tabulation.
  </p><p>
   Les mêmes données, extraites au format binaire. Les données sont
   affichées après filtrage au travers de l'outil Unix <code class="command">od -c</code>. La
   table a trois colonnes ; la première est de type <code class="type">char(2)</code>,
   la deuxième de type <code class="type">text</code> et la troisième de type <code class="type">integer</code>.
   Toutes les lignes ont une valeur NULL sur la troisième colonne.
   </p><pre class="programlisting">0000000   P   G   C   O   P   Y  \n 377  \r  \n  \0  \0  \0  \0  \0  \0
0000020  \0  \0  \0  \0 003  \0  \0  \0 002   A   F  \0  \0  \0 013   A
0000040   F   G   H   A   N   I   S   T   A   N 377 377 377 377  \0 003
0000060  \0  \0  \0 002   A   L  \0  \0  \0 007   A   L   B   A   N   I
0000100   E 377 377 377 377  \0 003  \0  \0  \0 002   D   Z  \0  \0  \0
0000120 007   A   L   G   E   R   I   E 377 377 377 377  \0 003  \0  \0
0000140  \0 002   Z   M  \0  \0  \0 006   Z   A   M   B   I   E 377 377
0000160 377 377  \0 003  \0  \0  \0 002   Z   W  \0  \0  \0  \b   Z   I
0000200   M   B   A   B   W   E 377 377 377 377 377 377
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.55.11" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">COPY</code> dans le standard SQL.
  </p><p>
   La syntaxe suivante était utilisée avant <span class="productname">PostgreSQL</span>
   9.0 et est toujours supportée :

   </p><pre class="synopsis">COPY <em class="replaceable"><code>nomtable</code></em> [ ( <em class="replaceable"><code>colonne</code></em> [, ...] ) ]
    FROM { '<em class="replaceable"><code>nomfichier</code></em>' | STDIN }
    [ [ WITH ]
        [ BINARY ]
	[ DELIMITER [ AS ] '<em class="replaceable"><code>caractère_délimiteur</code></em>' ]
	[ NULL [ AS ] '<em class="replaceable"><code>chaîne NULL</code></em>' ]
	[ CSV [ HEADER ]
	      [ QUOTE [ AS ] '<em class="replaceable"><code>caractère_guillemet</code></em>' ]
	      [ ESCAPE [ AS ] '<em class="replaceable"><code>caractère_échappement</code></em>' ]
	      [ FORCE NOT NULL <em class="replaceable"><code>colonne</code></em> [, ...] ] ] ]

COPY { <em class="replaceable"><code>nomtable</code></em> [ ( <em class="replaceable"><code>colonne</code></em> [, ...] ) ] | ( <em class="replaceable"><code>requête</code></em> ) }
    TO { '<em class="replaceable"><code>nomfichier</code></em>' | STDOUT }
    [ [ WITH ]
        [ BINARY ]
	[ DELIMITER [ AS ] '<em class="replaceable"><code>caractère_délimiteur</code></em>' ]
	[ NULL [ AS ] '<em class="replaceable"><code>chaîne NULL</code></em>' ]
	[ CSV [ HEADER ]
	      [ QUOTE [ AS ] '<em class="replaceable"><code>caractère_guillemet</code></em>' ]
	      [ ESCAPE [ AS ] '<em class="replaceable"><code>caractère_échappement</code></em>' ]
	      [ FORCE QUOTE <em class="replaceable"><code>colonne</code></em> [, ...] | * } ] ] ]
   </pre><p>

   Notez que, dans cette syntaxe, <code class="literal">BINARY</code> et
   <code class="literal">CSV</code> sont traités comme des mots-clés indépendants, pas
   comme des arguments à l'option <code class="literal">FORMAT</code>.
  </p><p>
   La syntaxe suivante, utilisée avant <span class="productname">PostgreSQL</span>
   version 7.3, est toujours supportée :

   </p><pre class="synopsis">COPY [ BINARY ] <em class="replaceable"><code>nom_table</code></em>
    FROM { '<em class="replaceable"><code>nom_fichier</code></em>' | STDIN }
    [ [USING] DELIMITERS '<em class="replaceable"><code>caractère_délimiteur</code></em>' ]
    [ WITH NULL AS '<em class="replaceable"><code>chaîne NULL</code></em>' ]

COPY [ BINARY ] <em class="replaceable"><code>nom_table</code></em>
    TO { '<em class="replaceable"><code>nom_fichier</code></em>' | STDOUT }
    [ [USING] DELIMITERS '<em class="replaceable"><code>caractère_délimiteur</code></em>' ]
    [ WITH NULL AS '<em class="replaceable"><code>chaîne NULL</code></em>' ]
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.3.55.12" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="progress-reporting.html#COPY-PROGRESS-REPORTING" title="27.4.3. Rapporter la progression de COPY">Section 27.4.3</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-commit-prepared.html" title="COMMIT PREPARED"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> COMMIT PREPARED</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-copy.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-create-access-method.html" title="CREATE ACCESS METHOD">CREATE ACCESS METHOD <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-copy.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/copy.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
