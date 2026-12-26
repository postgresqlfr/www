<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>43.2. Structure de PL/pgSQL</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpgsql-overview.html" title="43.1. Aperçu" /><link rel="next" href="plpgsql-declarations.html" title="43.3. Déclarations" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Structure de <span class="application">PL/pgSQL</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpgsql-overview.html" title="43.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql-declarations.html" title="43.3. Déclarations">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">43.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 43.3. Déclarations</td></tr></table></div><div class="sect1" id="PLPGSQL-STRUCTURE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">43.2. Structure de <span class="application">PL/pgSQL</span> <a href="#PLPGSQL-STRUCTURE" class="id_link">#</a></h2></div></div></div><p>
   Les fonctions écrites en <span class="application">PL/pgSQL</span> sont définies
   auprès du serveur en exécutant les commandes <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>. Une telle commande pourrait ressembler à
   ceci :
   </p><pre class="programlisting">
CREATE FUNCTION une_fonction(integer, text) RETURNS integer
AS '<em class="replaceable"><code>texte du corps de la fonction</code></em>'
LANGUAGE plpgsql;
   </pre><p>
   Le corps de la fonction est une simple chaîne littérale pour ce qui
   concerne <code class="command">CREATE FUNCTION</code>. Il est souvent utile
   d'utiliser les guillemets dollars (voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-DOLLAR-QUOTING" title="4.1.2.4. Constantes de chaînes avec guillemet dollar">Section 4.1.2.4</a>) pour écrire le corps de la fonction,
   plutôt que la syntaxe normale à base de guillemets simples. Sans les
   guillemets dollar, tout guillemet simple et antislashs dans le corps de
   la fonction doit être échappé en les doublant. Pratiquement tous les
   exemples de ce chapitre utilisent les littéraux en guillemets dollars dans
   les corps des fonctions.
  </p><p>
   <span class="application">PL/pgSQL</span> est un langage structuré en blocs.
   Le texte complet du corps d'une fonction doit être un
   <em class="firstterm">bloc</em>. Un bloc est défini comme :

   </p><pre class="synopsis">[<span class="optional"> &lt;&lt;<em class="replaceable"><code>label</code></em>&gt;&gt; </span>]
[<span class="optional"> DECLARE
    <em class="replaceable"><code>déclarations</code></em> </span>]
BEGIN
    <em class="replaceable"><code>instructions</code></em>
END [<span class="optional"> <em class="replaceable"><code>label</code></em> </span>];
   </pre><p>
  </p><p>
   Chaque déclaration et chaque expression au sein du bloc est terminé par un
   point-virgule. Un bloc qui apparaît à l'intérieur d'un autre bloc doit avoir
   un point-virgule après <code class="literal">END</code> (voir l'exemple ci-dessus) ;
   néanmoins, le <code class="literal">END</code> final qui conclut le corps d'une fonction
   n'a pas besoin de point-virgule.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Une erreur habituelle est d'écrire un point-virgule immédiatement
    après <code class="literal">BEGIN</code>. C'est incorrect et a comme résultat
    une erreur de syntaxe.
   </p></div><p>
   Un <em class="replaceable"><code>label</code></em> est seulement nécessaire si vous voulez
   identifier le bloc à utiliser dans une instruction <code class="literal">EXIT</code>
   ou pour qualifier les noms de variables déclarées dans le bloc. Si un label
   est écrit après <code class="literal">END</code>, il doit correspondre au label donné
   au début du bloc.
  </p><p>
   Tous les mots clés sont insensibles à la casse. Les identifiants sont
   convertis implicitement en minuscule sauf dans le cas de l'utilisation
   de guillemets doubles. Le comportement est donc identique à celui des
   commandes SQL habituelles.
  </p><p>
   Les commentaires fonctionnent de la même manière tant dans du
   <span class="application">PL/pgSQL</span> que dans le code SQL. Un double tiret
   (<code class="literal">--</code>) commence un commentaire et celui-ci continue jusqu'à
   la fin de la ligne. Un <code class="literal">/*</code> commence un bloc de
   commentaire qui continue jusqu'au <code class="literal">*/</code> correspondant. Les
   blocs de commentaires peuvent imbriquer les uns dans les autres.
  </p><p>
   Chaque expression de la section expression d'un bloc peut être un
   <em class="firstterm">sous-bloc</em>.  Les sous-blocs peuvent être utilisés pour
   des groupements logiques ou pour situer des variables locales dans un petit groupe
   d'instructions. Les variables déclarées dans un sous-bloc masquent toute
   variable nommée de façon similaire dans les blocs externes pendant toute la durée du
   sous-bloc. Cependant, vous pouvez accéder aux variables externes si vous
   qualifiez leur nom du label de leur bloc. Par exemple :
   </p><pre class="programlisting">CREATE FUNCTION une_fonction() RETURNS integer AS $$
&lt;&lt; blocexterne &gt;&gt;
DECLARE
    quantite integer := 30;
BEGIN
    RAISE NOTICE 'quantité vaut ici %', quantite;  -- affiche 30
    quantite := 50;
    --
    -- Crée un sous-bloc
    --
    DECLARE
        quantite integer := 80;
    BEGIN
        RAISE NOTICE 'quantite vaut ici %', quantite;  -- affiche 80
	RAISE NOTICE 'la quantité externe vaut ici %', blocexterne.quantite;  -- affiche 50
    END;

    RAISE NOTICE 'quantité vaut ici %', quantite;  -- affiche 50

    RETURN quantite;
END;
$$ LANGUAGE plpgsql;
   </pre><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il existe un bloc externe caché entourant le corps de
    toute fonction <span class="application">PL/pgSQL</span>. Ce bloc fournit la
    déclaration des paramètres de la fonction ainsi que quelques variables
    spéciales comme <code class="literal">FOUND</code> (voir la
    <a class="xref" href="plpgsql-statements.html#PLPGSQL-STATEMENTS-DIAGNOSTICS" title="43.5.5. Obtention du statut du résultat">Section 43.5.5</a>). Le bloc externe a pour
    label le nom de la fonction. Cela a pour conséquence que les paramètres et les
    variables spéciales peuvent être qualifiés du nom de la fonction.
   </p></div><p>
   Il est important de ne pas confondre l'utilisation de
   <code class="command">BEGIN</code>/<code class="command">END</code> pour grouper les instructions dans
   <span class="application">PL/pgSQL</span> avec les commandes pour le
   contrôle des transactions. Les <code class="command">BEGIN</code>/<code class="command">END</code> de
   <span class="application">PL/pgSQL</span> ne servent qu'au groupement ; ils ne débutent
   ni ne terminent une transaction. Voir <a class="xref" href="plpgsql-transactions.html" title="43.8. Gestion des transactions">Section 43.8</a>
   pour plus d'informations sur la gestion des transactions dans
   <span class="application">PL/pgSQL</span>. De plus, un bloc contenant une clause
   <code class="literal">EXCEPTION</code> forme réellement une sous-transaction qui peut
   être annulée sans affecter la transaction externe. Pour plus d'informations
   sur ce point, voir la <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-ERROR-TRAPPING" title="43.6.8. Récupérer les erreurs">Section 43.6.8</a>.
  </p></div></div></body></html>