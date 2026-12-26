<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>LOAD</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-listen.html" title="LISTEN" /><link rel="next" href="sql-lock.html" title="LOCK" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">LOAD</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-listen.html" title="LISTEN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-lock.html" title="LOCK">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">LISTEN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> LOCK</td></tr></table></div><div class="refentry" id="SQL-LOAD"><div class="titlepage"></div><a id="id-1.9.3.154.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">LOAD</span></h2><p>LOAD — Charger une bibliothèque partagée</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">LOAD '<em class="replaceable"><code>fichier</code></em>'
  </pre></div><div class="refsect1" id="SQL-LOAD-DESCRIPTION"><h2>Description</h2><p>
   Cette commande charge une bibliothèque partagée dans l'espace d'adressage de
   <span class="productname">PostgreSQL</span>. Si le fichier a déjà été chargé, la
   commande ne fait rien. Les fichiers des bibliothèques partagées contenant
   des fonctions C sont automatiquement chargés à chaque fois qu'une de leur
   fonctions est appelée. Du coup, un appel explicite à <code class="command">LOAD</code>
   est habituellement seulement nécessaire pour charger une bibliothèque qui
   modifie le comportement du serveur via des <span class="quote">« <span class="quote">points d'accroche</span> »</span>
   plutôt qu'en fournissant un ensemble de fonctions.
  </p><p>
   Le nom du fichier de la bibliothèque est typiquement donné sous la forme
   d'un simple nom de fichier, qui est cherché dans le chemin de recherches
   des bibliothèques du serveur (configuré avec <a class="xref" href="runtime-config-client.html#GUC-DYNAMIC-LIBRARY-PATH">dynamic_library_path</a>). Il peut aussi être donné sous la
   forme d'un nom complet. Quelque soit le cas, l'extension du nom de fichier
   pour les bibliothèques partagées de la plateforme peut être omise. Voir
   <a class="xref" href="xfunc-c.html#XFUNC-C-DYNLOAD" title="38.10.1. Chargement dynamique">Section 38.10.1</a> pour plus d'informations sur ce sujet.
  </p><a id="id-1.9.3.154.5.4" class="indexterm"></a><p>
   Les utilisateurs normaux peuvent seulement utiliser <code class="command">LOAD</code>
   avec des bibliothèques situées dans <code class="filename">$libdir/plugins/</code>
    --  le <em class="replaceable"><code>nom_fichier</code></em> indiqué
   doit commencer avec cette chaîne exacte. (Il est de la responsabilité de
   l'administrateur de bases de données de s'assurer que seules des bibliothèques
   <span class="quote">« <span class="quote">sûres</span> »</span> y sont installées.)
  </p></div><div class="refsect1" id="SQL-LOAD-COMPAT"><h2>Compatibilité</h2><p>
   <code class="command">LOAD</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.154.7"><h2>Voir aussi</h2><p>
   <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>
  </p></div></div></div></body></html>