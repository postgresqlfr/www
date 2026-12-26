<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>2.4. Remplir une table avec des lignes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-table.html" title="2.3. Créer une nouvelle table" /><link rel="next" href="tutorial-select.html" title="2.5. Interroger une table" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Remplir une table avec des lignes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-table.html" title="2.3. Créer une nouvelle table">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-select.html" title="2.5. Interroger une table">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">2.3. Créer une nouvelle table </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 2.5. Interroger une table</td></tr></table></div><div class="sect1" id="TUTORIAL-POPULATE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">2.4. Remplir une table avec des lignes <a href="#TUTORIAL-POPULATE" class="id_link">#</a></h2></div></div></div><a id="id-1.4.4.5.2" class="indexterm"></a><p>
    L'instruction <code class="command">INSERT</code> est utilisée pour remplir une table
    avec des lignes :

</p><pre class="programlisting">INSERT INTO temps VALUES ('San Francisco', 46, 50, 0.25, '1994-11-27');</pre><p>

    Notez que tous les types utilisent des formats d'entrées plutôt évidents.
    Les constantes qui ne sont pas des valeurs numériques simples doivent être
    habituellement entourées par des guillemets simples (<code class="literal">'</code>)
    comme dans l'exemple. Le type <code class="type">date</code> est en réalité tout à fait
    flexible dans ce qu'il accepte, mais, pour ce tutoriel, nous collerons au
    format non ambigu montré ici.
   </p><p>
    Le type <code class="type">point</code> demande une paire de coordonnées en entrée, comme
    cela est montré ici :
</p><pre class="programlisting">INSERT INTO villes VALUES ('San Francisco', '(-194.0, 53.0)');</pre><p>
   </p><p>
    La syntaxe utilisée jusqu'à maintenant nécessite de se rappeler l'ordre des
    colonnes. Une syntaxe alternative vous autorise à lister les colonnes
    explicitement :
</p><pre class="programlisting">INSERT INTO temps (ville, t_basse, t_haute, prcp, date)
    VALUES ('San Francisco', 43, 57, 0.0, '1994-11-29');</pre><p>
    Vous pouvez lister les colonnes dans un ordre différent si vous le souhaitez
    ou même omettre certaines colonnes ; par exemple, si la précipitation est
    inconnue :
</p><pre class="programlisting">INSERT INTO temps (date, ville, t_haute, t_basse)
    VALUES ('1994-11-29', 'Hayward', 54, 37);</pre><p>
    De nombreux développeurs considèrent que le listage explicite des colonnes
    est un meilleur style que de compter sur l'ordre implicite.
   </p><p>
    Merci d'exécuter toutes les commandes vues ci-dessus de façon à avoir des
    données sur lesquelles travailler dans les prochaines sections.
   </p><p>
    <a id="id-1.4.4.5.7.1" class="indexterm"></a>

    Vous auriez pu aussi utiliser <code class="command">COPY</code> pour charger de
    grandes quantités de données depuis des fichiers texte. C'est habituellement
    plus rapide, car la commande <code class="command">COPY</code> est optimisée pour cet
    emploi, mais elle est moins flexible que <code class="command">INSERT</code>. Par
    exemple :

</p><pre class="programlisting">COPY temps FROM '/home/utilisateur/temps.txt';</pre><p>

    où le nom du fichier source doit être disponible sur la machine qui exécute
    le processus serveur, car le processus serveur lit le fichier directement.
    Les données insérées ci-dessus dans la table temps peuvent aussi être
    insérées à partir d'un fichier contenant (les valeurs sont séparées d'une
    tabulation) :

</p><pre class="programlisting">
San Francisco    46    50    0.25    1994-11-27
San Francisco    43    57    0.0    1994-11-29
Hayward    37    54    \N    1994-11-29
</pre><p>

    Vous avez plus d'informations sur la commande <code class="command">COPY</code> dans
    <a class="xref" href="sql-copy.html" title="COPY"><span class="refentrytitle">COPY</span></a>.
   </p></div></div></body></html>