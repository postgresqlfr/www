<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>46.9. Fonctions outils</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpython-transactions.html" title="46.8. Gestion des transactions" /><link rel="next" href="plpython-python23.html" title="46.10. Python 2 versus Python 3" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Fonctions outils</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-transactions.html" title="46.8. Gestion des transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-python23.html" title="46.10. Python 2 versus Python 3">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">46.8. Gestion des transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 46.10. Python 2 versus Python 3</td></tr></table></div><div class="sect1" id="PLPYTHON-UTIL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">46.9. Fonctions outils <a href="#PLPYTHON-UTIL" class="id_link">#</a></h2></div></div></div><p>
   Le module <code class="literal">plpy</code> fournit aussi les fonctions
   </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="literal">plpy.debug(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr><tr><td><code class="literal">plpy.log(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr><tr><td><code class="literal">plpy.info(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr><tr><td><code class="literal">plpy.notice(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr><tr><td><code class="literal">plpy.warning(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr><tr><td><code class="literal">plpy.error(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr><tr><td><code class="literal">plpy.fatal(<em class="replaceable"><code>msg, **kwargs</code></em>)</code></td></tr></table><p>
   <a id="id-1.8.11.17.2.3" class="indexterm"></a>
   <code class="function">plpy.error</code> et <code class="function">plpy.fatal</code>
   lèvent une exception Python qui, si non attrapée, se propage à la requête
   appelante causant l'annulation de la transaction ou sous-transaction en
   cours. <code class="literal">raise plpy.Error(<em class="replaceable"><code>msg</code></em>)</code>
   et <code class="literal">raise plpy.Fatal(<em class="replaceable"><code>msg</code></em>)</code> sont
   équivalent à appeler, respectivement,
   <code class="literal">plpy.error(<em class="replaceable"><code>msg</code></em>)</code> et
   <code class="literal">plpy.fatal(<em class="replaceable"><code>msg</code></em>)</code>, mais la forme
   <code class="literal">raise</code> n'autorise pas de passer des arguments par mot clé.
   Les autres fonctions génèrent uniquement des messages de
   niveaux de priorité différents. Que les messages d'une priorité particulière
   soient reportés au client, écrit dans les journaux du serveur ou les deux,
   cette configuration est contrôlée par les variables <a class="xref" href="runtime-config-logging.html#GUC-LOG-MIN-MESSAGES">log_min_messages</a> et <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a>.
   Voir le <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour plus d'informations.
  </p><p>
   L'argument <em class="replaceable"><code>msg</code></em> est donné en tant qu'argument de
   position. Pour des raisons de compatibilité descendante, plus d'un argument
   de position doit être donné. Dans ce cas, la représentation en chaîne de
   caractères de la ligne des arguments de position devient le message
   rapporté au client.
  </p><p>
   Les arguments suivant par mot clé seulement sont
   acceptés :
   </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="literal">detail</code></td></tr><tr><td><code class="literal">hint</code></td></tr><tr><td><code class="literal">sqlstate</code></td></tr><tr><td><code class="literal">schema_name</code></td></tr><tr><td><code class="literal">table_name</code></td></tr><tr><td><code class="literal">column_name</code></td></tr><tr><td><code class="literal">datatype_name</code></td></tr><tr><td><code class="literal">constraint_name</code></td></tr></table><p>
   La représentation en chaine des objets passés en argument par mot clé
   seulement est utilisé pour enrichir les messages rapportés au client.
   Par exemple :

   </p><pre class="programlisting">
CREATE FUNCTION raise_custom_exception() RETURNS void AS $$
plpy.error("custom exception message",
           detail="some info about exception",
           hint="hint for users")
$$ LANGUAGE plpython3u;

=# SELECT raise_custom_exception();
ERROR:  plpy.Error: custom exception message
DETAIL:  some info about exception
HINT:  hint for users
CONTEXT:  Traceback (most recent call last):
 PL/Python function "raise_custom_exception", line 4, in &lt;module&gt;
   hint="hint for users")
 PL/Python function "raise_custom_exception"
   </pre><p>
  </p><p>
   Voici un autre ensemble de fonctions outils :
   <code class="literal">plpy.quote_literal(<em class="replaceable"><code>string</code></em>)</code>,
   <code class="literal">plpy.quote_nullable(<em class="replaceable"><code>string</code></em>)</code> et
   <code class="literal">plpy.quote_ident(<em class="replaceable"><code>string</code></em>)</code>.
   Elles sont équivalentes aux fonctions internes de mise entre
   guillemets décrites dans <a class="xref" href="functions-string.html" title="9.4. Fonctions et opérateurs sur des chaînes de caractères">Section 9.4</a>. Elles
   sont utiles lors de la construction de requêtes. Un équivalent
   PL/Python d'une requête SQL dynamique pour <a class="xref" href="plpgsql-statements.html#PLPGSQL-QUOTE-LITERAL-EXAMPLE" title="Exemple 43.1. Mettre entre guillemets des valeurs dans des requêtes dynamiques">Exemple 43.1</a> serait :
   </p><pre class="programlisting">
plpy.execute("UPDATE tbl SET %s = %s WHERE key = %s" % (
    plpy.quote_ident(colname),
    plpy.quote_nullable(newvalue),
    plpy.quote_literal(keyvalue)))
   </pre><p>
  </p></div></div></body></html>