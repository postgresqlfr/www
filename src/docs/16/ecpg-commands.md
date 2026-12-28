---
title: "36.3. Exécuter des Commandes SQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Exécuter des Commandes SQL</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-commands.html">18</a> / <a href="../17/ecpg-commands.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-commands.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ecpg-connect.html" title="36.2. Gérer les Connexions à la Base de Données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.2. Gérer les Connexions à la Base de Données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-commands.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-variables.html" title="36.4. Utiliser des Variables Hôtes">36.4. Utiliser des Variables Hôtes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 36\.3\. Exécuter des Commandes SQL { id="ECPG-COMMANDS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-commands.html#ECPG-EXECUTING">36.3.1. Exécuter des Ordres SQL</a></span></dt><dt><span class="sect2"><a href="ecpg-commands.html#ECPG-CURSORS">36.3.2. Utiliser des Curseurs</a></span></dt><dt><span class="sect2"><a href="ecpg-commands.html#ECPG-TRANSACTIONS">36.3.3. Gérer les Transactions</a></span></dt><dt><span class="sect2"><a href="ecpg-commands.html#ECPG-PREPARED">36.3.4. Requêtes préparées</a></span></dt></dl></div><p>
   Toute commande SQL peut être exécutée à l'intérieur d'une application
   SQL embarquée.
   Voici quelques exemples montrant comment le faire.
  </p></div>

### 36\.3\.1\. Exécuter des Ordres SQL { id="ECPG-EXECUTING" }

<div class="pgContent"><p>
    Créer une table :
    </p><pre class="programlisting">
EXEC SQL CREATE TABLE truc (nombre integer, ascii char(16));
EXEC SQL CREATE UNIQUE INDEX num1 ON truc(nombre);
EXEC SQL COMMIT;
    </pre><p>
   </p><p>
    Insérer des lignes :
    </p><pre class="programlisting">
EXEC SQL INSERT INTO truc (nombre, ascii) VALUES (9999, 'doodad');
EXEC SQL COMMIT;
    </pre><p>
   </p><p>
    Supprimer des lignes :
    </p><pre class="programlisting">
EXEC SQL DELETE FROM truc WHERE nombre = 9999;
EXEC SQL COMMIT;
    </pre><p>
   </p><p>
    Mettre à jour des lignes :
    </p><pre class="programlisting">
EXEC SQL UPDATE truc
    SET ascii = 'trucmachin'
    WHERE nombre = 9999;
EXEC SQL COMMIT;
    </pre><p>
   </p><p>
    Les ordres <code class="literal">SELECT</code> qui retournent un seul enregistrement
    peuvent aussi être exécutés en utilisant <code class="literal">EXEC SQL</code> directement.
    Pour traiter des jeux de résultats de plusieurs enregistrements, une application
    doit utiliser un curseur; voyez <a class="xref" href="ecpg-commands.html#ECPG-CURSORS" title="36.3.2. Utiliser des Curseurs">Section 36.3.2</a> plus bas.
    (Exceptionnellement, une application peut récupérer plusieurs enregistrements
    en une seule fois dans une variable hôte tableau; voyez <a class="xref" href="ecpg-variables.html#ECPG-VARIABLES-ARRAYS" title="36.4.4.3.1. Arrays">Section 36.4.4.3.1</a>.)
   </p><p>
    Select mono-ligne :
    </p><pre class="programlisting">
EXEC SQL SELECT truc INTO :trucmachin FROM table1 WHERE ascii = 'doodad';
    </pre><p>
   </p><p>
    De même, un paramètre de configuration peut être récupéré
    avec la commande <code class="literal">SHOW</code> :
    </p><pre class="programlisting">
EXEC SQL SHOW search_path INTO :var;
    </pre><p>
   </p><p>
    Les tokens de la forme
    <code class="literal">:<em class="replaceable"><code>quelquechose</code></em></code> sont des
    <em class="firstterm">variables hôtes</em>, c'est-à-dire qu'ils font
    référence à des variables dans le programme C. Elles sont expliquées
    dans <a class="xref" href="ecpg-variables.html" title="36.4. Utiliser des Variables Hôtes">Section 36.4</a>.
   </p></div>

### 36\.3\.2\. Utiliser des Curseurs { id="ECPG-CURSORS" }

<div class="pgContent"><p>
    Pour récupérer un résultat contenant plusieurs enregistrements, une
    application doit déclarer un curseur et récupérer chaque enregistrement
    de ce curseur. Les étapes pour déclarer un curseur sont les suivantes:
    déclarer le curseur, l'ouvrir, récupérer un enregistrement à partir du
    curseur, répéter, et finalement le fermer.
   </p><p>
    Select avec des curseurs :
    </p><pre class="programlisting">
EXEC SQL DECLARE truc_machin CURSOR FOR
    SELECT nombre, ascii FROM foo
    ORDER BY ascii;
EXEC SQL OPEN truc_machin;
EXEC SQL FETCH truc_machin INTO :TrucMachin, MachinChouette;
...
EXEC SQL CLOSE truc_machin;
EXEC SQL COMMIT;
    </pre><p>
   </p><p>
    Pour plus de détails sur la déclaration d'un curseur, voir <a class="xref" href="ecpg-sql-declare.html" title="DECLARE">DECLARE</a> ; Pour plus de détails sur la récupération
    des enregistrements depuis un curseur, voir <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a>.
   </p><div class="note"><h3 class="title">Note</h3><p>
     La commande <code class="command">DECLARE</code> ne déclenche pas réellement
     l'envoi d'un ordre au serveur PostgreSQL. Le curseur est ouvert
     dans le processus serveur (en utilisant la commande
     <code class="command">DECLARE</code>) au moment où la commande
     <code class="command">OPEN</code> est exécutée.
    </p></div></div>

### 36\.3\.3\. Gérer les Transactions { id="ECPG-TRANSACTIONS" }

<div class="pgContent"><p>
    Dans le mode par défaut, les ordres SQL ne sont validés que quand
    <code class="command">EXEC SQL COMMIT</code> est envoyée. L'interface SQL
    embarquée supporte aussi l'auto-commit des transactions (de façon
    similaire au comportement de <span class="application">psql</span>) via
    l'option de ligne de commande <code class="option">-t</code> d'<code class="command">ecpg</code>
    (voyez <a class="xref" href="app-ecpg.html" title="ecpg"><span class="refentrytitle"><span class="application">ecpg</span></span></a>) ou par l'ordre
    <code class="literal">EXEC SQL SET AUTOCOMMIT TO ON</code>. En mode auto-commit,
    chaque commande est validée automatiquement sauf si elle se trouve dans
    un bloc explicite de transaction. Ce mode peut être explicitement désactivé
    en utilisant <code class="literal">EXEC SQL SET AUTOCOMMIT TO OFF</code>.
   </p><p>
    Les commandes suivantes de gestion de transaction sont disponibles :

    </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-TRANSACTIONS-EXEC-SQL-COMMIT"><span class="term"><code class="literal">EXEC SQL COMMIT</code></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-COMMIT" class="id_link">#</a></dt><dd><p>
        Valider une transaction en cours.
       </p></dd><dt id="ECPG-TRANSACTIONS-EXEC-SQL-ROLLBACK"><span class="term"><code class="literal">EXEC SQL ROLLBACK</code></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-ROLLBACK" class="id_link">#</a></dt><dd><p>
        Annuler une transaction en cours.
       </p></dd><dt id="ECPG-TRANSACTIONS-EXEC-SQL-PREPARE-TRANSACTION"><span class="term"><code class="literal">EXEC SQL PREPARE TRANSACTION </code><em class="replaceable"><code>transaction_id</code></em></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-PREPARE-TRANSACTION" class="id_link">#</a></dt><dd><p>
        Préparer la transaction courante pour une transaction en deux phases.
       </p></dd><dt id="ECPG-TRANSACTIONS-EXEC-SQL-COMMIT-PREPARED"><span class="term"><code class="literal">EXEC SQL COMMIT PREPARED </code><em class="replaceable"><code>transaction_id</code></em></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-COMMIT-PREPARED" class="id_link">#</a></dt><dd><p>
        Valide une transaction qui est dans un état préparé.
       </p></dd><dt id="ECPG-TRANSACTIONS-EXEC-SQL-ROLLBACK-PREPARED"><span class="term"><code class="literal">EXEC SQL ROLLBACK PREPARED </code><em class="replaceable"><code>transaction_id</code></em></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-ROLLBACK-PREPARED" class="id_link">#</a></dt><dd><p>
        Annule une transaction qui est dans un état préparé.
       </p></dd><dt id="ECPG-TRANSACTIONS-EXEC-SQL-AUTOCOMMIT-ON"><span class="term"><code class="literal">EXEC SQL SET AUTOCOMMIT TO ON</code></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-AUTOCOMMIT-ON" class="id_link">#</a></dt><dd><p>
        Activer le mode auto-commit.
       </p></dd><dt id="ECPG-TRANSACTIONS-EXEC-SQL-AUTOCOMMIT-OFF"><span class="term"><code class="literal">EXEC SQL SET AUTOCOMMIT TO OFF</code></span> <a href="#ECPG-TRANSACTIONS-EXEC-SQL-AUTOCOMMIT-OFF" class="id_link">#</a></dt><dd><p>
        Désactiver le mode auto-commit. C'est la valeur par défaut.
       </p></dd></dl></div><p>
   </p></div>

### 36\.3\.4\. Requêtes préparées { id="ECPG-PREPARED" }

<div class="pgContent"><p>
    Quand les valeurs à passer à un ordre SQL ne sont pas connues au
    moment de la compilation, ou que le même ordre SQL va être utilisé
    de nombreuses fois, les requêtes préparées peuvent être utiles.
   </p><p>
    L'ordre est préparé en utilisant la commande <code class="literal">PREPARE</code>.
    Pour les valeurs qui ne sont pas encore connues, utilisez le substitut
    <span class="quote">« <span class="quote"><code class="literal">?</code></span> »</span>:
    </p><pre class="programlisting">
EXEC SQL PREPARE stmt1 FROM "SELECT oid, datname FROM pg_database WHERE oid = ?";
    </pre><p>
   </p><p>
    Si un ordre retourne une seule ligne, l'application peut appeler
    <code class="literal">EXECUTE</code> après <code class="literal">PREPARE</code> pour
    exécuter l'ordre, en fournissant les vraies valeurs pour les substituts
    avec une clause <code class="literal">USING</code> :
    </p><pre class="programlisting">
EXEC SQL EXECUTE stmt1 INTO :dboid, :dbname USING 1;
    </pre><p>
   </p><p>
    Si un ordre retourne plusieurs enregistrements, l'application peut
    utiliser un curseur déclarés en se servant d'une requête préparée.
    Pour lier les paramètres d'entrée, le curseur doit être ouvert avec une
    clause <code class="literal">USING</code> :
    </p><pre class="programlisting">
EXEC SQL PREPARE stmt1 FROM "SELECT oid,datname FROM pg_database WHERE oid &gt; ?";
EXEC SQL DECLARE foo_bar CURSOR FOR stmt1;

/* Quand la fin du jeu de résultats est atteinte, sortir de la boucle while */
EXEC SQL WHENEVER NOT FOUND DO BREAK;

EXEC SQL OPEN foo_bar USING 100;
...
while (1)
{
    EXEC SQL FETCH NEXT FROM foo_bar INTO :dboid, :dbname;
    ...
}
EXEC SQL CLOSE foo_bar;
    </pre><p>
   </p><p>
    Quand vous n'avez plus besoin de la requête préparée, vous devriez
    la désallouer :
    </p><pre class="programlisting">
EXEC SQL DEALLOCATE PREPARE <em class="replaceable"><code>nom</code></em>;
    </pre><p>
   </p><p>
    Pour plus de détails sur <code class="literal">PREPARE</code>,
    voyez <a class="xref" href="ecpg-sql-prepare.html" title="PREPARE">PREPARE</a>. Voyez aussi
    <a class="xref" href="ecpg-dynamic.html" title="36.5. SQL Dynamique">Section 36.5</a> pour plus de détails à propos
    de l'utilisation des substituts et des paramètres d'entrée.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ecpg-connect.html" title="36.2. Gérer les Connexions à la Base de Données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.2. Gérer les Connexions à la Base de Données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-commands.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-variables.html" title="36.4. Utiliser des Variables Hôtes">36.4. Utiliser des Variables Hôtes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/ecpg-commands.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ecpg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
