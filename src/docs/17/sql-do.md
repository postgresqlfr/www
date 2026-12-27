---
title: "DO"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DO</span><div class="supported-versions">Supported Versions: <a href="../18/sql-do.html">18</a> / <strong>17</strong> / <a href="../16/sql-do.html">16</a> / <a href="../15/sql-do.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-discard.html" title="DISCARD">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-drop-access-method.html" title="DROP ACCESS METHOD">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DISCARD </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP ACCESS METHOD</td></tr></table></div><a id="SQL-DO"></a><div class="titlepage"></div><a id="id-1.9.3.102.1" class="indexterm"></a><a id="id-1.9.3.102.2" class="indexterm"></a></div>

## <span class="refentrytitle">DO</span>

<div class="pgContent"><p>DO — exécute un bloc de code anonyme</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DO [ LANGUAGE <em class="replaceable"><code>nom_langage</code></em> ] <em class="replaceable"><code>code</code></em>
  </pre></div>

## Description { id="id-1.9.3.102.6" }

<div class="pgContent"><p>
   <code class="command">DO</code> exécute un bloc de code anonyme, autrement dit une
   fonction temporaire dans le langage de procédure indiqué.
  </p><p>
   Le bloc de code est traité comme le corps d'une fonction sans paramètre et
   renvoyant <code class="type">void</code>. Il est analysé et exécuté une seule fois.
  </p><p>
   La clause <code class="literal">LANGUAGE</code> optionnelle est utilisable avant ou
   après le bloc de code.
  </p></div>

## Paramètres { id="id-1.9.3.102.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>code</code></em></span></dt><dd><p>
      Le code à exécuter. Il doit être spécifié comme une chaîne litérale,
      tout comme une fonction <code class="command">CREATE FUNCTION</code>. L'utilisation
      de la syntaxe des guillemets dollar est recommandée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_langage</code></em></span></dt><dd><p>
      Le nom du langage utilisé par le code. Par défaut à
      <code class="literal">plpgsql</code>.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.102.8" }

<div class="pgContent"><p>
   Le langage de procédure utilisé doit déjà être installé dans la base de
   données avec l'instruction <code class="command">CREATE LANGUAGE</code>.
   <code class="literal">plpgsql</code> est installé par défaut contrairement aux autres
   langages.
  </p><p>
   L'utilisateur doit avoir le droit <code class="literal">USAGE</code> sur le langage
   de procédures ou être un superutilisateur s'il ne s'agit pas d'un langage
   de confiance. Il s'agit des mêmes prérequis que pour la création d'une
   fonction dans ce langage.
  </p><p>
   Si <code class="command">DO</code> est exécuté dans un bloc de transaction, alors le
   code de la procédure ne peut pas exécuter des instructions de contrôle de
   la transaction. Ce type d'instruction n'est autorisé que si
   <code class="command">DO</code> est exécuté dans sa propre transaction.
  </p></div>

## Exemples { id="SQL-DO-EXAMPLES" }

<div class="pgContent"><p>
   Donner les droits sur toutes les vues du schéma <code class="literal">public</code>
   au rôle <code class="literal">webuser</code> :
   </p><pre class="programlisting">
DO $$DECLARE r record;
BEGIN
    FOR r IN SELECT table_schema, table_name FROM information_schema.tables
             WHERE table_type = 'VIEW' AND table_schema = 'public'
    LOOP
        EXECUTE 'GRANT ALL ON ' || quote_ident(r.table_schema) || '.' || quote_ident(r.table_name) || ' TO webuser';
    END LOOP;
END$$;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.102.10" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">DO</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.102.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a></span></div>
