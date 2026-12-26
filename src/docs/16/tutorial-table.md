<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2.3. Créer une nouvelle table</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-concepts.html" title="2.2. Concepts" /><link rel="next" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Créer une nouvelle table</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-concepts.html" title="2.2. Concepts">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.2. Concepts </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.4. Remplir une table avec des lignes</td></tr></table></div><div class="sect1" id="TUTORIAL-TABLE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2.3. Créer une nouvelle table <a href="#TUTORIAL-TABLE" class="id_link">#</a></h2></div></div></div><a id="id-1.4.4.4.2" class="indexterm"></a><p>
    Vous pouvez créer une nouvelle table en spécifiant le nom de la table,
    suivi du nom de toutes les colonnes et de leur type :

</p><pre class="programlisting">CREATE TABLE temps (
    ville           varchar(80),
    t_basse         int,           -- température basse
    t_haute         int,           -- température haute
    prcp            real,          -- précipitation
    date            date
);</pre><p>

    Vous pouvez saisir cela dans <code class="command">psql</code> avec les sauts de
    lignes. <code class="command">psql</code> reconnaîtra que la commande n'est pas
    terminée jusqu'à arriver à un point-virgule.
   </p><p>
    Les espaces blancs (c'est-à-dire les espaces, les tabulations et les
    retours à la ligne) peuvent être librement utilisés dans les commandes SQL.
    Cela signifie que vous pouvez saisir la commande ci-dessus alignée
    différemment ou même sur une seule ligne. Deux tirets
    (<span class="quote">« <span class="quote"><code class="literal">--</code></span> »</span>) introduisent des commentaires. Ce
    qui les suit est ignoré jusqu'à la fin de la ligne. SQL est insensible à
    la casse pour les mots-clés et les identifiants, excepté quand les
    identifiants sont entre doubles guillemets pour préserver leur casse (non
    fait ci-dessus).
   </p><p>
    <code class="type">varchar(80)</code> spécifie un type de données pouvant contenir une
    chaîne de caractères arbitraires de 80 caractères au maximum.
    <code class="type">int</code> est le type entier normal. <code class="type">real</code> est un type
    pour les nombres décimaux en simple précision. <code class="type">date</code> devrait
    s'expliquer de lui-même (oui, la colonne de type <code class="type">date</code> est
    aussi nommée <code class="structfield">date</code> ; cela peut être commode
    ou porter à confusion, à vous de choisir).
   </p><p>
    <span class="productname">PostgreSQL</span> prend en charge les types
    <acronym class="acronym">SQL</acronym> standards <code class="type">int</code>, <code class="type">smallint</code>,
    <code class="type">real</code>, <code class="type">double precision</code>,
    <code class="type">char(<em class="replaceable"><code>N</code></em>)</code>,
    <code class="type">varchar(<em class="replaceable"><code>N</code></em>)</code>, <code class="type">date</code>,
    <code class="type">time</code>, <code class="type">timestamp</code> et <code class="type">interval</code>, ainsi
    que d'autres types d'utilité générale et un riche ensemble de types
    géométriques. <span class="productname">PostgreSQL</span> peut être personnalisé
    avec un nombre arbitraire de types de données définis par l'utilisateur. En
    conséquence, les noms des types ne sont pas des mots-clés dans la syntaxe
    sauf lorsqu'il est requis de supporter des cas particuliers dans la norme
    <acronym class="acronym">SQL</acronym>.
   </p><p>
    Le second exemple stockera des villes et leur emplacement géographique
    associé :
</p><pre class="programlisting">CREATE TABLE villes (
    nom            varchar(80),
    emplacement    point
);</pre><p>
    Le type <code class="type">point</code> est un exemple d'un type de données spécifique à
    <span class="productname">PostgreSQL</span>.
   </p><p>
    <a id="id-1.4.4.4.8.1" class="indexterm"></a>

    Pour finir, vous devez savoir que si vous n'avez plus besoin d'une table ou
    que vous voulez la recréer différemment, vous pouvez la supprimer en
    utilisant la commande suivante :
</p><pre class="synopsis">DROP TABLE <em class="replaceable"><code>nom_table</code></em>;</pre><p>
   </p></div></div></body></html>