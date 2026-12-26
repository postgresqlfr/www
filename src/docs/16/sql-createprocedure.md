<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE PROCEDURE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createpolicy.html" title="CREATE POLICY" /><link rel="next" href="sql-createpublication.html" title="CREATE PUBLICATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE PROCEDURE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createpolicy.html" title="CREATE POLICY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createpublication.html" title="CREATE PUBLICATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE POLICY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE PUBLICATION</td></tr></table></div><div class="refentry" id="SQL-CREATEPROCEDURE"><div class="titlepage"></div><a id="id-1.9.3.76.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE PROCEDURE</span></h2><p>CREATE PROCEDURE — définit une nouvelle procédure stockée</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE [ OR REPLACE ] PROCEDURE
    <em class="replaceable"><code>nom</code></em> ( [ [ <em class="replaceable"><code>mode_argument</code></em> ] [ <em class="replaceable"><code>nom_argument</code></em> ] <em class="replaceable"><code>type_argument</code></em> [ { DEFAULT | = } <em class="replaceable"><code>expr_defaut</code></em> ] [, ...] ] )
  { LANGUAGE <em class="replaceable"><code>nom_langage</code></em>
    | TRANSFORM { FOR TYPE <em class="replaceable"><code>nom_type</code></em> } [, ... ]
    | [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    | SET <em class="replaceable"><code>parametre_configuration</code></em> { TO <em class="replaceable"><code>valeur</code></em> | = <em class="replaceable"><code>valeur</code></em> | FROM CURRENT }
    | AS '<em class="replaceable"><code>definition</code></em>'
    | AS '<em class="replaceable"><code>fichier_objet</code></em>', '<em class="replaceable"><code>symbole_lien</code></em>'
    | <em class="replaceable"><code>corps_sql</code></em>
  } ...
  </pre></div><div class="refsect1" id="SQL-CREATEPROCEDURE-DESCRIPTION"><h2>Description</h2><p>
   <code class="command">CREATE PROCEDURE</code> définit une nouvelle procédure.
   <code class="command">CREATE OR REPLACE PROCEDURE</code> va définir une nouvelle
   procédure, ou remplacer une définition existante.
   Pour pouvoir définir une procédure, l'utilisateur doit avoir le privilège
   <code class="literal">USAGE</code> sur le langage.
  </p><p>
   Si le nom du schéma est inclus, alors la procédure est créée dans le
   schéma spécifié. Sinon elle est créée dans le schéma courant.
   Le nom de la nouvelle procédure ne doit correspondre à aucune procédure
   ou fonction existante possédant les mêmes types d'arguments dans le même
   schéma. Cependant, des procédures et fonctions avec des arguments de types
   différents peuvent partager le même nom (on appelle cela
   <em class="firstterm">surcharge</em> ou
   <span class="foreignphrase"><em class="foreignphrase"><em class="firstterm">overloading</em></em></span>).
  </p><p>
   Pour remplacer la définition en cours d'une procédure existante, utilisez
   <code class="command">CREATE OR REPLACE PROCEDURE</code>. Il n'est pas possible de
   changer le nom ou les types d'arguments d'une procédure avec cette méthode
   (si vous le faites, vous créez en fait une nouvelle procédure distincte).
  </p><p>
   Si <code class="command">CREATE OR REPLACE PROCEDURE</code> est utilisé pour
   remplacer une procédure existante, le propriétaire et les permissions sur
   la procédure ne changent pas. Toutes les autres propriétés de la
   procédure se voient assignées les valeurs spécifiées dans la commande.
   Vous devez être propriétaire de la procédure pour la remplacer (cela
   fonctionne aussi si vous êtes membre du rôle propriétaire).
  </p><p>
   L'utilisateur qui crée la procédure devient son propriétaire.
  </p><p>
   Pour pouvoir créer une procédure, vous devez avoir le
   privilège <code class="literal">USAGE</code> sur les types des arguments.
  </p><p>
   La lecture de <a class="xref" href="xfunc.html" title="38.3. Fonctions utilisateur">Section 38.3</a> fournit des informations
   supplémentaires sur l'écriture de procédures.
  </p></div><div class="refsect1" id="id-1.9.3.76.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié par un schéma) de la procédure à
      créer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_argument</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>, <code class="literal">OUT</code>,
      <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>. Sans précision,
      le défaut est <code class="literal">IN</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_argument</code></em></span></dt><dd><p>
      Le nom d'un argument.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_argument</code></em></span></dt><dd><p>
      Le(s) type(s) des arguments de la procédure (éventuellement
      qualifiés par un schéma), s'il y en a. Ils peuvent être les types de
      base, des types composites, des domaines, ou des références à un
      type d'une colonne d'une table.
     </p><p>
      Selon le langage d'implémentation, il peut être permis de spécifier
      des <span class="quote">« <span class="quote">pseudo-types</span> »</span> comme <code class="type">cstring</code>.
      Les pseudo-types indiquent le type d'argument que est soit incomplètement
      spécifié, soit en dehors des types de données ordinaires.
     </p><p>
      On fait référence au type d'une colonne en écrivant
      <code class="literal"><em class="replaceable"><code>table_name</code></em>.<em class="replaceable"><code>column_name</code></em>%TYPE</code>.
      Cette fonctionnalité permet parfois de rendre une procédure
      indépendante des changements de définition d'une table.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expr_defaut</code></em></span></dt><dd><p>
      Une expression à utiliser comme valeur par défaut si le paramètre
      n'est pas spécifié. L'expression doit respecter le type d'argument
      du paramètre.
      Tous les paramètres en entrée suivant un paramètre avec une valeur
      par défaut doivent en avoir une également.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_langage</code></em></span></dt><dd><p>
      Le nom du langage dans lequel la procédure est implémentée. Ce peut être
      <code class="literal">sql</code>, <code class="literal">c</code>,
      <code class="literal">internal</code> ou le nom d'un langage procédural défini
      par l'utilisateur, par exemple <code class="literal">plpgsql</code>. La valeur
      par défaut est <code class="literal">sql</code> si <em class="replaceable"><code>corps_sql</code></em> est indiqué.  Mettre le nom
      entre  guillemets simples est obsolète et exige une casse identique.
     </p></dd><dt><span class="term"><code class="literal">TRANSFORM { FOR TYPE <em class="replaceable"><code>nom_type</code></em> } [, ... ] }</code></span></dt><dd><p>
      Liste les transformations qu'un appel à la procédure devrait appliquer.
      Les transformations opèrent des conversions entre les types SQL et les
      types de données spécifiques au langage ;
      voir <a class="xref" href="sql-createtransform.html" title="CREATE TRANSFORM"><span class="refentrytitle">CREATE TRANSFORM</span></a>. D'habitude les implémentations
      des langages procéduraux connaissent d'entrée les types internes,
      ces derniers n'ont donc pas besoin d'être listés ici. Si une
      implémentation d'un langage procédural ne sait pas traiter un type et
      qu'aucune transformation n'est fournie, elle se rabattra sur un
      comportement par défaut pour convertir les données, mais cela dépend
      de l'implémentation.
     </p></dd><dt><span class="term"><code class="literal">[<span class="optional">EXTERNAL</span>] SECURITY INVOKER</code><br /></span><span class="term"><code class="literal">[<span class="optional">EXTERNAL</span>] SECURITY DEFINER</code></span></dt><dd><p><code class="literal">SECURITY INVOKER</code> indique que la procédure doit
      être exécutée avec les privilèges de l'utilisateur qui l'appelle. C'est
      le défaut. <code class="literal">SECURITY DEFINER</code> spécifie que la procédure
      doit être exécutée avec les privilèges de l'utilisateur qui la possède.
     </p><p>
      Le mot clé <code class="literal">EXTERNAL</code> est permis pour la conformité
      envers le standard SQL, mais il est optionnel puisque, contrairement au SQL,
      cette fonctionnalité concerne toutes les procédures, et pas seulement les
      externes.
     </p><p>
      Une procédure <code class="literal">SECURITY DEFINER</code> ne peut exécuter des
      commandes de contrôle de transaction (par exemple <code class="command">COMMIT</code>
      et <code class="command">ROLLBACK</code>, selon le langage).
     </p></dd><dt><span class="term"><em class="replaceable"><code>parametre_configuration</code></em><br /></span><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Avec la clause <code class="literal">SET</code>, le paramètre de configuration
      indiqué sera positionné à la valeur spécifiée à l'entrée dans la
      procédure, puis restauré à la valeur précédente à la sortie.
      <code class="literal">SET FROM CURRENT</code> mémorise la valeur du paramètre en
      cours au moment où <code class="command">CREATE PROCEDURE</code> a été exécuté
      comme la valeur à appliquer à l'entrée dans la procédure.
     </p><p>
      Si une clause <code class="literal">SET</code> est attachée à une procédure, alors
      les effets d'une commande <code class="command">SET LOCAL</code> exécutée au sein
      de la procédure pour la même variable sont restreints à cette
      procédure : l'ancienne valeur du paramètre est toujours restaurée à
      la sortie de la procédure.

      Cependant, une commande <code class="command">SET</code> ordinaire (sans
      <code class="literal">LOCAL</code>) a priorité sur la clause
      <code class="literal">SET</code>, tout comme elle le ferait sur un ordre
      <code class="command">SET LOCAL</code> précédent : les effets d'une telle
      commande persisteront après la sortie de la procédure, à moins que la
      transaction en cours ne soit annulée.
     </p><p>
      Si une clause <code class="literal">SET</code> est attachée à une procédure, alors
      cette procédure ne peut exécuter d'ordres de contrôle de transaction
      (comme <code class="command">COMMIT</code>et <code class="command">ROLLBACK</code>,
      selon le langage).
     </p><p>
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a>
      pour plus d'informations sur les noms et valeurs de paramètres
      autorisés.
     </p></dd><dt><span class="term"><em class="replaceable"><code>definition</code></em></span></dt><dd><p>
      Une chaîne de caractères constante définissant la procédure ; sa
      signification dépend du langage. Ce peut être un nom de procédure interne,
      le chemin d'un fichier objet, un ordre SQL, ou du texte dans un langage
      procédural.
     </p><p>
      Le <span class="foreignphrase"><em class="foreignphrase">dollar quoting</em></span> (voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-DOLLAR-QUOTING" title="4.1.2.4. Constantes de chaînes avec guillemet dollar">Section 4.1.2.4</a>) est souvent utile pour écrire
      la chaîne de définition de la fonction, plutôt que la syntaxe normale à
      simple guillemet. Sans <span class="foreignphrase"><em class="foreignphrase">dollar quoting</em></span>,
      le moindre guillemet ou  <span class="foreignphrase"><em class="foreignphrase">backslash</em></span> dans
      la définition de la procédure doit être échappé et donc doublé.
     </p></dd><dt><span class="term"><code class="literal"><em class="replaceable"><code>fichier_objet</code></em>, <em class="replaceable"><code>symbole_lien</code></em></code></span></dt><dd><p>
      Cette forme de la clause <code class="literal">AS</code> est utilisée pour les
      procédures en C chargées dynamiquement, quand le nom de la procédure dans
      le code source en C n'est pas le même que le nom de la procédure SQL. La
      chaîne <em class="replaceable"><code>fichier_objet</code></em> est
      le nom de la bibliothèque partagée contenant la procédure C compilée, et est
      interprétée comme dans la commande <a class="link" href="sql-load.html" title="LOAD"><code class="command">LOAD</code></a>. La chaîne
      <em class="replaceable"><code>symbole_lien</code></em> est le symbole
      de lien de la procédure, c'est-à-dire le nom de la procédure dans le code
      source en C. Si le symbole de lien est absent, on suppose qu'il est le
      même que le nom de la procédure en train d'être définie.
     </p><p>
      Quand des commandes <code class="command">CREATE PROCEDURE</code> répétées se
      réfèrent au même fichier objet, celui-ci n'est chargé d'une fois par
      session. Pour décharger et recharger le fichier (peut-être pendant le
      développement), démarrez une nouvelle session.
     </p></dd><dt><span class="term"><em class="replaceable"><code>corps_sql</code></em></span></dt><dd><p>
       Le corps d'une procédure <code class="literal">LANGUAGE SQL</code>. Cela devrait
       être un bloc
</p><pre class="programlisting">
BEGIN ATOMIC
  <em class="replaceable"><code>instruction</code></em>;
  <em class="replaceable"><code>instruction</code></em>;
  ...
  <em class="replaceable"><code>instruction</code></em>;
END
</pre><p>
      </p><p>
       Ceci est similaire à écrire le texte du corps de la procédure sous la
       forme d'une chaîne constante
       (voir <em class="replaceable"><code>definition</code></em> ci-dessus), mais il existe
       quelques différences : Cette forme fonctionne seulement pour
       <code class="literal">LANGUAGE SQL</code>, la forme de chaîne constante
       fonctionne pour tous les langages. Cette forme est analysée au moment
       de la défintion de la procédure, la forme de chaîne constante est
       analysée au moment de l'exécution ; de ce fait, cette forme ne
       supporte pas les arguments de type polymorphique et les autres
       constructions qui ne sont pas analysables au moment de la définition.
       Cette forme traque les dépendances entres la procédure et les objets
       utilisés dans le corps de la procédure, donc un <code class="literal">DROP
       ... CASCADE</code> fonctionnera correctement, alors que la forme
       utilisant une chaîne pourrait laisser des procédures invalides. Enfin,
       cette forme est plus compatible avec le standard SQL et les autres
       implémentations SQL.
      </p></dd></dl></div></div><div class="refsect1" id="SQL-CREATEPROCEDURE-NOTES"><h2>Notes</h2><p>
   voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> pour plus de détails sur la
   création de fonctions, qui s'appliquent aussi aux procédures.
  </p><p>
   Utilisez <a class="xref" href="sql-call.html" title="CALL"><span class="refentrytitle">CALL</span></a> pour exécuter une procédure.
  </p></div><div class="refsect1" id="SQL-CREATEPROCEDURE-EXAMPLES"><h2>Exemples</h2><p>
  </p><pre class="programlisting">
CREATE PROCEDURE insert_data(a integer, b integer)
LANGUAGE SQL
AS $$
INSERT INTO tbl VALUES (a);
INSERT INTO tbl VALUES (b);
$$;
  </pre><p>
   ou
</p><pre class="programlisting">
CREATE PROCEDURE insert_data(a integer, b integer)
LANGUAGE SQL
BEGIN ATOMIC
  INSERT INTO tbl VALUES (a);
  INSERT INTO tbl VALUES (b);
END;
</pre><p>
   et l'appeler ainsi :
</p><pre class="programlisting">
CALL insert_data(1, 2);
</pre></div><div class="refsect1" id="SQL-CREATEPROCEDURE-COMPAT"><h2>Compatibilité</h2><p>
   Une commande <code class="command">CREATE PROCEDURE</code> est définie dans le
   standard SQL. L'implémentation de <span class="productname">PostgreSQL</span>
   peut être utilisée d'une façon compatible mais a de nombreuses extensions.
   Pour plus de détails, voir aussi <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.76.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="refentrytitle">ALTER PROCEDURE</span></a>, <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a>, <a class="xref" href="sql-call.html" title="CALL"><span class="refentrytitle">CALL</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a></span></div></div></div></body></html>