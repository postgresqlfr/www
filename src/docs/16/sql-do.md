<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DO</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-discard.html" title="DISCARD" /><link rel="next" href="sql-drop-access-method.html" title="DROP ACCESS METHOD" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DO</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-discard.html" title="DISCARD">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-drop-access-method.html" title="DROP ACCESS METHOD">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DISCARD </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP ACCESS METHOD</td></tr></table></div><div class="refentry" id="SQL-DO"><div class="titlepage"></div><a id="id-1.9.3.102.1" class="indexterm"></a><a id="id-1.9.3.102.2" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DO</span></h2><p>DO — exécute un bloc de code anonyme</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DO [ LANGUAGE <em class="replaceable"><code>nom_langage</code></em> ] <em class="replaceable"><code>code</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.102.6"><h2>Description</h2><p>
   <code class="command">DO</code> exécute un bloc de code anonyme, autrement dit une
   fonction temporaire dans le langage de procédure indiqué.
  </p><p>
   Le bloc de code est traité comme le corps d'une fonction sans paramètre et
   renvoyant <code class="type">void</code>. Il est analysé et exécuté une seule fois.
  </p><p>
   La clause <code class="literal">LANGUAGE</code> optionnelle est utilisable avant ou
   après le bloc de code.
  </p></div><div class="refsect1" id="id-1.9.3.102.7"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>code</code></em></span></dt><dd><p>
      Le code à exécuter. Il doit être spécifié comme une chaîne litérale,
      tout comme une fonction <code class="command">CREATE FUNCTION</code>. L'utilisation
      de la syntaxe des guillemets dollar est recommandée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_langage</code></em></span></dt><dd><p>
      Le nom du langage utilisé par le code. Par défaut à
      <code class="literal">plpgsql</code>.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.102.8"><h2>Notes</h2><p>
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
  </p></div><div class="refsect1" id="SQL-DO-EXAMPLES"><h2>Exemples</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.102.10"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">DO</code> dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.102.11"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createlanguage.html" title="CREATE LANGUAGE"><span class="refentrytitle">CREATE LANGUAGE</span></a></span></div></div></div></body></html>