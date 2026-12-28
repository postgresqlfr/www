---
title: "43.3. Fonctions incluses"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Fonctions incluses</span><div class="supported-versions">Supported Versions: <a href="../18/plperl-builtins.html">18</a> / <strong>17</strong> / <a href="../16/plperl-builtins.html">16</a> / <a href="../15/plperl-builtins.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plperl-data.html" title="43.2. Valeurs en PL/Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.2. Valeurs en PL/Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 43. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plperl-builtins.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plperl-global.html" title="43.4. Valeurs globales dans PL/Perl">43.4. Valeurs globales dans PL/Perl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 43\.3\. Fonctions incluses { id="PLPERL-BUILTINS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plperl-builtins.html#PLPERL-DATABASE">43.3.1. Accès à la base de données depuis PL/Perl</a></span></dt><dt><span class="sect2"><a href="plperl-builtins.html#PLPERL-UTILITY-FUNCTIONS">43.3.2. Fonctions utiles en PL/Perl</a></span></dt></dl></div></div>

### 43\.3\.1\. Accès à la base de données depuis PL/Perl { id="PLPERL-DATABASE" }

<div class="pgContent"><p>
    L'accès à la base de données à l'intérieur de vos fonctions écrites en Perl
    peut se faire à partir des fonctions suivantes :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      <code class="literal"><code class="function">spi_exec_query</code>(<em class="replaceable"><code>query</code></em> [, <em class="replaceable"><code>limit</code></em>])</code>
      <a id="id-1.8.10.11.2.3.1.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       <code class="literal">spi_exec_query</code> exécute une commande SQL et renvoie
       l'ensemble complet de la ligne comme une référence à un table de
       références hachées. Si <em class="replaceable"><code>limit</code></em> est indiqué et
       est supérieur à zéro, alors <code class="function">spi_exec_query</code> récupère
       au plus <em class="replaceable"><code>limit</code></em> lignes, tout comme si la requête
       avait une clause <code class="literal">LIMIT</code>. Omettre
       <em class="replaceable"><code>limit</code></em> ou indiquer 0 fait disparaître la limite
       de lignes.
      </p><p>
       <span class="emphasis"><em>Vous ne devez utiliser cette commande
       que lorsque vous savez que l'ensemble de résultat sera relativement
       petit.</em></span> Voici un exemple d'une requête (commande
       <code class="command">SELECT</code>) avec le nombre optionnel maximum de
       lignes :
       </p><pre class="programlisting">$rv = spi_exec_query('SELECT * FROM ma_table', 5);</pre><p>
       Ceci entrevoit cinq lignes au maximum de la table
       <code class="literal">ma_table</code>. Si <code class="literal">ma_table</code> a une
       colonne <code class="literal">ma_colonne</code>, vous obtenez la valeur de la
       ligne <code class="literal">$i</code> du résultat de cette façon :
       </p><pre class="programlisting">$foo = $rv-&gt;{rows}[$i]-&gt;{ma_colonne};</pre><p>
       Le nombre total des lignes renvoyées d'une requête
       <code class="command">SELECT</code> peut être accédé de cette façon :
       </p><pre class="programlisting">$nrows = $rv-&gt;{processed}</pre><p>
     </p><p>
       Voici un exemple en utilisant un type de commande différent :
       </p><pre class="programlisting">$query = "INSERT INTO ma_table VALUES (1, 'test')";
$rv = spi_exec_query($query);</pre><p>
       Ensuite, vous pouvez accéder au statut de la commande (c'est-à-dire,
       <code class="literal">SPI_OK_INSERT</code>) de cette façon :
       </p><pre class="programlisting">$res = $rv-&gt;{status};</pre><p>
       Pour obtenir le nombre de lignes affectées, exécutez :
       </p><pre class="programlisting">$nrows = $rv-&gt;{processed};</pre><p>
     </p><p>
       Voici un exemple complet :
       </p><pre class="programlisting">CREATE TABLE test (
    i int,
    v varchar
    );

INSERT INTO test (i, v) VALUES (1, 'première ligne');
INSERT INTO test (i, v) VALUES (2, 'deuxième ligne');
INSERT INTO test (i, v) VALUES (3, 'troisième ligne');
INSERT INTO test (i, v) VALUES (4, 'immortel');

CREATE OR REPLACE FUNCTION test_munge() RETURNS SETOF test AS $$
    my $rv = spi_exec_query('select i, v from test;');
    my $status = $rv-&gt;{status};
    my $nrows = $rv-&gt;{processed};
    foreach my $rn (0 .. $nrows - 1) {
        my $row = $rv-&gt;{rows}[$rn];
        $row-&gt;{i} += 200 if defined($row-&gt;{i});
        $row-&gt;{v} =~ tr/A-Za-z/a-zA-Z/ if (defined($row-&gt;{v}));
        return_next($row);
    }
    return undef;
$$ LANGUAGE plperl;

SELECT * FROM test_munge();
       </pre><p>
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">spi_query(<em class="replaceable"><code>command</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.2.1.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">spi_fetchrow(<em class="replaceable"><code>cursor</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.2.2.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">spi_cursor_close(<em class="replaceable"><code>cursor</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.2.3.2" class="indexterm"></a>
     </span></dt><dd><p>
       <code class="literal">spi_query</code> et <code class="literal">spi_fetchrow</code>
       fonctionnent ensemble comme une paire d'ensembles de lignes pouvant être
       assez importants ou pour les cas où vous souhaitez renvoyer les lignes dès
       qu'elles arrivent. <code class="literal">spi_fetchrow</code> fonctionne
       <span class="emphasis"><em>seulement</em></span> avec <code class="literal">spi_query</code>. L'exemple
       suivant illustre comment vous les utilisez ensemble :

       </p><pre class="programlisting">CREATE TYPE foo_type AS (the_num INTEGER, the_text TEXT);

CREATE OR REPLACE FUNCTION lotsa_md5 (INTEGER) RETURNS SETOF foo_type AS $$
    use Digest::MD5 qw(md5_hex);
    my $file = '/usr/share/dict/words';
    my $t = localtime;
    elog(NOTICE, "opening file $file at $t" );
    open my $fh, '&lt;', $file # ooh, it's a file access!
        or elog(ERROR, "cannot open $file for reading: $!");
    my @words = &lt;$fh&gt;;
    close $fh;
    $t = localtime;
    elog(NOTICE, "closed file $file at $t");
    chomp(@words);
    my $row;
    my $sth = spi_query("SELECT * FROM generate_series(1,$_[0]) AS b(a)");
    while (defined ($row = spi_fetchrow($sth))) {
        return_next({
            the_num =&gt; $row-&gt;{a},
            the_text =&gt; md5_hex($words[rand @words])
        });
    }
    return;
$$ LANGUAGE plperlu;

SELECT * from lotsa_md5(500);
       </pre><p>
      </p><p>
       Habituellement, <code class="function">spi_fetchrow</code> devra être répété jusqu'à
       ce qu'il renvoie <code class="literal">undef</code>, indiquant qu'il n'y a plus de
       lignes à lire. Le curseur renvoyé par <code class="literal">spi_query</code> est
       automatiquement libéré quand
       <code class="function">spi_fetchrow</code> renvoie <code class="literal">undef</code>. Si vous
       ne souhaitez pas lire toutes les lignes, appelez à la place
       <code class="function">spi_cursor_close</code> pour libérer le curseur. Un échec ici
       résultera en des pertes mémoire.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">spi_prepare(<em class="replaceable"><code>command</code></em>, <em class="replaceable"><code>argument types</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.3.1.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">spi_query_prepared(<em class="replaceable"><code>plan</code></em>, <em class="replaceable"><code>arguments</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.3.2.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">spi_exec_prepared(<em class="replaceable"><code>plan</code></em> [, <em class="replaceable"><code>attributes</code></em>], <em class="replaceable"><code>arguments</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.3.3.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">spi_freeplan(<em class="replaceable"><code>plan</code></em>)</code></code>
      <a id="id-1.8.10.11.2.3.3.4.2" class="indexterm"></a>
     </span></dt><dd><p>
       <code class="literal">spi_prepare</code>, <code class="literal">spi_query_prepared</code>,
       <code class="literal">spi_exec_prepared</code> et <code class="literal">spi_freeplan</code>
       implémentent la même fonctionnalité, mais pour des requêtes préparées.
       <code class="literal">spi_prepare</code> accepte une chaîne pour la requête avec des
       arguments numérotés ($1, $2, etc) et une liste de chaînes indiquant le type
       des arguments :
       </p><pre class="programlisting">
$plan = spi_prepare('SELECT * FROM test WHERE id &gt; $1 AND name = $2', 'INTEGER', 'TEXT');
       </pre><p>
       Une fois qu'un plan est préparé suite à un appel à
       <code class="literal">spi_prepare</code>, le plan peut être utilisé à la place de la
       requête, soit dans <code class="literal">spi_exec_prepared</code>, où le résultat est
       identique à celui renvoyé par <code class="literal">spi_exec_query</code>, soit dans
       <code class="literal">spi_query_prepared</code> qui renvoie un curseur exactement comme
       le fait <code class="literal">spi_query</code>, qui peut ensuite être passé à
       <code class="literal">spi_fetchrow</code>. Le deuxième paramètre, optionnel, de
       <code class="literal">spi_exec_prepared</code> est une référence hachée des
       attributs ; le seul attribut actuellement supporté est
       <code class="literal">limit</code>, qui configure le nombre maximum de lignes renvoyées
       par une requête.
       Omettre <code class="literal">limit</code> ou le configurer à zéro fait qu'il n'y
       a pas de limite de lignes.
      </p><p>
       L'avantage des requêtes préparées est que cela rend possible l'utilisation
       d'un plan préparé par plusieurs exécutions de la requête. Une fois que le
       plan n'est plus utile, il peut être libéré avec
       <code class="literal">spi_freeplan</code> :
      </p><p>
       </p><pre class="programlisting">
CREATE OR REPLACE FUNCTION init() RETURNS VOID AS $$
        $_SHARED{my_plan} = spi_prepare( 'SELECT (now() + $1)::date AS now', 'INTERVAL');
$$ LANGUAGE plperl;

CREATE OR REPLACE FUNCTION add_time( INTERVAL ) RETURNS TEXT AS $$
        return spi_exec_prepared(
                $_SHARED{my_plan},
                $_[0]
        )-&gt;{rows}-&gt;[0]-&gt;{now};
$$ LANGUAGE plperl;

CREATE OR REPLACE FUNCTION done() RETURNS VOID AS $$
        spi_freeplan( $_SHARED{my_plan});
        undef $_SHARED{my_plan};
$$ LANGUAGE plperl;

SELECT init();
SELECT add_time('1 day'), add_time('2 days'), add_time('3 days');
SELECT done();

  add_time  |  add_time  |  add_time
------------+------------+------------
 2005-12-10 | 2005-12-11 | 2005-12-12
       </pre><p>
      </p><p>
       Notez que l'indice du paramètre dans <code class="literal">spi_prepare</code> est
       défini via $1, $2, $3, etc, donc évitez de déclarer des chaînes de requêtes
       qui pourraient aisément amener des bogues difficiles à trouver et corriger.
      </p><p>
       Cet autre exemple illustre l'utilisation d'un paramètre optionnel avec
       <code class="literal">spi_exec_prepared</code> :
      </p><p>
       </p><pre class="programlisting">
CREATE TABLE hosts AS SELECT id, ('192.168.1.'||id)::inet AS address FROM generate_series(1,3) AS id;

CREATE OR REPLACE FUNCTION init_hosts_query() RETURNS VOID AS $$
        $_SHARED{plan} = spi_prepare('SELECT * FROM hosts WHERE address &lt;&lt; $1', 'inet');
$$ LANGUAGE plperl;

CREATE OR REPLACE FUNCTION query_hosts(inet) RETURNS SETOF hosts AS $$
        return spi_exec_prepared(
                $_SHARED{plan},
                {limit =&gt; 2},
                $_[0]
        )-&gt;{rows};
$$ LANGUAGE plperl;

CREATE OR REPLACE FUNCTION release_hosts_query() RETURNS VOID AS $$
        spi_freeplan($_SHARED{plan});
        undef $_SHARED{plan};
$$ LANGUAGE plperl;

SELECT init_hosts_query();
SELECT query_hosts('192.168.1.0/30');
SELECT release_hosts_query();

    query_hosts
-----------------
 (1,192.168.1.1)
 (2,192.168.1.2)
(2 rows)
       </pre><p>
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">spi_commit()</code></code>
      <a id="id-1.8.10.11.2.3.4.1.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">spi_rollback()</code></code>
      <a id="id-1.8.10.11.2.3.4.2.2" class="indexterm"></a>
     </span></dt><dd><p>
       Valide ou annule la transaction en cours. Ceci peut seulement être
       appelé dans une procédure ou un code de bloc anonyme (commande
       <code class="command">DO</code>) appelé au plus haut niveau. (Notez qu'il n'est
       pas possible d'exécuter les commandes SQL <code class="command">COMMIT</code> ou
       <code class="command">ROLLBACK</code> via <code class="function">spi_exec_query</code> ou
       similaire. Cela doit se faire en utilisant ces fonctions.) À la fin
       d'une transaction, une nouvelle transaction est automatiquement
       démarrée, donc il n'y a pas de fonction séparée pour cela.
      </p><p>
       En voici un exemple :
       </p><pre class="programlisting">
CREATE PROCEDURE transaction_test1()
LANGUAGE plperl
AS $$
foreach my $i (0..9) {
    spi_exec_query("INSERT INTO test1 (a) VALUES ($i)");
    if ($i % 2 == 0) {
        spi_commit();
    } else {
        spi_rollback();
    }
}
$$;

CALL transaction_test1();
       </pre><p>
      </p></dd></dl></div></div>

### 43\.3\.2\. Fonctions utiles en PL/Perl { id="PLPERL-UTILITY-FUNCTIONS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      <code class="literal"><code class="function">elog(<em class="replaceable"><code>level</code></em>, <em class="replaceable"><code>msg</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.1.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Produit un message de trace ou d'erreur. Les niveaux possibles sont
       <code class="literal">DEBUG</code>, <code class="literal">LOG</code>, <code class="literal">INFO</code>,
       <code class="literal">NOTICE</code>, <code class="literal">WARNING</code> et <code class="literal">ERROR</code>.
       <code class="literal">ERROR</code> lève une condition d'erreur ; si elle n'est pas
       récupérée par le code Perl l'entourant, l'erreur se propage à
       l'extérieur de la requête appelante, causant l'annulation de la
       transaction ou sous-transaction en cours. Ceci est en fait identique à
       la commande <code class="literal">die</code> de Perl. Les autres niveaux génèrent
       seulement des messages de niveaux de priorité différents. Le fait que
       les messages d'un niveau de priorité particulier soient rapportés au
       client, écrit dans les journaux du serveur, voire les deux, est contrôlé
       par les variables de configuration <a class="xref" href="runtime-config-logging.html#GUC-LOG-MIN-MESSAGES">log_min_messages</a> et <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a>. Voir le <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> pour plus d'informations.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">quote_literal(<em class="replaceable"><code>string</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.2.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne la chaîne donnée convenablement placé entre simple guillemets pour être utilisée comme une chaîne littérale au sein
       d'une chaîne représentant un ordre SQL. Les simples guillemets et antislashs de la chaîne sont correctement doublés
       Notez que <code class="function">quote_literal</code> retourne undef avec une entrée undef ; si l'argument
       peut être undef, <code class="function">quote_nullable</code> est souvent plus approprié.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">quote_nullable(<em class="replaceable"><code>string</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.3.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne la chaîne donnée convenablement placé entre simple guillemets pour être utilisée comme une chaîne littérale au sein
       d'une chaîne représentant un ordre SQL. Si l'argument d'entrée est undef, retourne la chaîne "NULL" sans simple guillemet.
       Les simples guillemets et antislashs de la chaîne sont correctement doublés
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">quote_ident(<em class="replaceable"><code>string</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.4.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne la chaîne donnée convenablement placé entre guillemets pour être utilisée
       comme un identifiant au sein d'une chaîne représentant un ordre SQL.
       Les guillemets sont ajoutées seulement si cela est nécessaire (i.e. si
       la chaîne contient des caractères non-identifiant ou est en majuscule).
       Les guillemets  de la chaîne seront convenablement doublés.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">decode_bytea(<em class="replaceable"><code>string</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.5.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne les données binaires non échappées représentées par le contenu de
       la chaîne donnée, qui doit être encodé au format <code class="type">bytea</code>.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">encode_bytea(<em class="replaceable"><code>string</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.6.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne sous la forme d'un <code class="type">bytea</code> le contenu binaire dans la chaîne passé en argument.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">encode_array_literal(<em class="replaceable"><code>array</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.7.1.2" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="literal"><code class="function">encode_array_literal(<em class="replaceable"><code>array</code></em>, <em class="replaceable"><code>delimiter</code></em>)</code></code>
     </span></dt><dd><p>
       Retourne le contenu de tableau passé par référence sous forme d'une chaîne littérale.
       (voir <a class="xref" href="arrays.html#ARRAYS-INPUT" title="8.15.2. Saisie de valeurs de type tableau">Section 8.15.2</a>).
       Retourne la valeur de l'argument non altérée si ce n'est pas une référence à un tableau.
       Le délimiteur utilisé entre les éléments du tableau sous forme littérale sera par défaut "<code class="literal">, </code>"
       si aucun délimiteur n'est spécifié ou s'il est undef.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">encode_typed_literal(<em class="replaceable"><code>value</code></em>, <em class="replaceable"><code>typename</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.8.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Convertit une variable Perl en une valeur du type de données passé
       en second argument et renvoie une représentation de type chaîne pour
       cette valeur. Gère correctement les tableaux imbriqués et les valeurs
       de types composites.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">encode_array_constructor(<em class="replaceable"><code>array</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.9.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne le contenu de tableau passé par référence sous forme d'une chaîne
       permettant de construire un tableau en SQL.
       (voir <a class="xref" href="sql-expressions.html#SQL-SYNTAX-ARRAY-CONSTRUCTORS" title="4.2.12. Constructeurs de tableaux">Section 4.2.12</a>).
       Chaque élément est entouré de simple guillemets par <code class="function">quote_nullable</code>.
       Retourne la valeur de l'argument, entouré de simple guillemets par <code class="function">quote_nullable</code>,
       si ce n'est pas une référence à un tableau.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">looks_like_number(<em class="replaceable"><code>string</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.10.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Retourne une valeur vraie si le contenu de la chaîne passée ressemble à
       un nombre, selon l'interprétation de Perl, et faux dans le cas contraire.
       Retourne undef si undef est passé en argument. Tout espace en début et fin de chaîne sont
       ignorés. <code class="literal">Inf</code> et <code class="literal">Infinity</code> sont vu comme des nombres.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="function">is_array_ref(<em class="replaceable"><code>argument</code></em>)</code></code>
      <a id="id-1.8.10.11.3.2.11.1.2" class="indexterm"></a>
     </span></dt><dd><p>
       Renvoie une valeur true si l'argument donné peut être traité comme une
       référence de tableau, c'est-à-dire si la référence de l'argument est
       <code class="literal">ARRAY</code> ou <code class="literal">PostgreSQL::InServer::ARRAY</code>.
       Renvoie false sinon.
      </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plperl-data.html" title="43.2. Valeurs en PL/Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.2. Valeurs en PL/Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 43. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plperl-builtins.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plperl-global.html" title="43.4. Valeurs globales dans PL/Perl">43.4. Valeurs globales dans PL/Perl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/plperl-builtins.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plperl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
