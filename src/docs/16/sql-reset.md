<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>RESET</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT" /><link rel="next" href="sql-revoke.html" title="REVOKE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">RESET</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-revoke.html" title="REVOKE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">RELEASE SAVEPOINT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> REVOKE</td></tr></table></div><div class="refentry" id="SQL-RESET"><div class="titlepage"></div><a id="id-1.9.3.165.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">RESET</span></h2><p>RESET — réinitialise un paramètre d'exécution à sa valeur par défaut</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">RESET <em class="replaceable"><code>paramètre_configuration</code></em>
RESET ALL
  </pre></div><div class="refsect1" id="id-1.9.3.165.5"><h2>Description</h2><p>
   <code class="command">RESET</code> réinitialise les paramètres d'exécution à leur
   valeur par défaut. <code class="command">RESET</code> est une alternative à
   </p><pre class="synopsis">SET <em class="replaceable"><code>paramètre_configuration</code></em> TO DEFAULT
   </pre><p>
   On pourra se référer à <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> pour plus de
   détails.
  </p><p>
   La valeur par défaut est définie comme la valeur qu'aurait la variable si
   aucune commande <code class="command">SET</code> n'avait modifié sa valeur pour la session en
   cours. La source effective de cette valeur peut être dans les valeurs par défaut
   compilées, le fichier de configuration, les options de la ligne de
   commande ou les paramétrages spécifiques à la base de données ou à
   l'utilisateur. Ceci est subtilement différent de le définir comme
   <span class="quote">« <span class="quote">la valeur qu'a le paramètre au lancement de la session</span> »</span> parce
   que, si la valeur provenait du fichier de configuration, elle sera
   annulée par ce qui est spécifié maintenant dans le fichier de configuration.
   Voir <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour les détails.
  </p><p>
   Le comportement transactionnel de <code class="command">RESET</code> est identique à
   celui de la commande <code class="command">SET</code> : son effet sera annulée
   par une annulation de la transaction.
  </p></div><div class="refsect1" id="id-1.9.3.165.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>paramètre_configuration</code></em></span></dt><dd><p>
      Nom d'un paramètre configurable. Les paramètres disponibles sont
      documentés dans <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> et sur la page de
      référence <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>.
     </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
      Réinitialise tous les paramètres configurables à l'exécution.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.165.7"><h2>Exemples</h2><p>
   Pour réinitialiser <code class="varname">timezone</code> :
   </p><pre class="screen">RESET timezone;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.165.8"><h2>Compatibilité</h2><p>
   <code class="command">RESET</code> est une extension de
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.165.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a>, <a class="xref" href="sql-show.html" title="SHOW"><span class="refentrytitle">SHOW</span></a></span></div></div></div></body></html>