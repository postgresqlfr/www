<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>pg_config</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pgbench.html" title="pgbench" /><link rel="next" href="app-pgdump.html" title="pg_dump" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_config</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgbench.html" title="pgbench">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgdump.html" title="pg_dump">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pgbench</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_dump</span></td></tr></table></div><div class="refentry" id="APP-PGCONFIG"><div class="titlepage"></div><a id="id-1.9.4.12.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">pg_config</span></span></h2><p>pg_config — récupèrer des informations sur la version installée de
   <span class="productname">PostgreSQL</span></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.4.12.4.1"><code class="command">pg_config</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div><div class="refsect1" id="id-1.9.4.12.5"><h2>Description</h2><p>
   L'outil <span class="application">pg_config</span> affiche les paramètres de configuration de
   la version installée de <span class="productname">PostgreSQL</span>. Il peut, par
   exemple, d'être utilisé par des paquets logiciels qui souhaitent s'interfacer
   avec <span class="productname">PostgreSQL</span> pour faciliter la recherche des fichiers
   d'entêtes requis et des bibliothèques.
  </p></div><div class="refsect1" id="id-1.9.4.12.6"><h2>Options</h2><p>
   Pour utiliser <span class="application">pg_config</span>, une ou plusieurs des
   options suivantes doivent être fournies :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--bindir</code></span></dt><dd><p>
       Afficher l'emplacement des exécutables utilisateur. Par exemple,
       pour trouver le programme <code class="command">psql</code>. C'est aussi
       normalement l'emplacement du programme <code class="filename">pg_config</code>.
      </p></dd><dt><span class="term"><code class="option">--docdir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de documentation.
      </p></dd><dt><span class="term"><code class="option">--htmldir</code></span></dt><dd><p>
       Affiche l'emplacement des fichiers de documentation HTML.
      </p></dd><dt><span class="term"><code class="option">--includedir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers d'entêtes C des interfaces clientes.
      </p></dd><dt><span class="term"><code class="option">--pkgincludedir</code></span></dt><dd><p>
       Afficher l'emplacement des autres fichiers d'entête C.
      </p></dd><dt><span class="term"><code class="option">--includedir-server</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers d'entêtes C pour la programmation du
       serveur.
      </p></dd><dt><span class="term"><code class="option">--libdir</code></span></dt><dd><p>
       Afficher l'emplacement des bibliothèques.
      </p></dd><dt><span class="term"><code class="option">--pkglibdir</code></span></dt><dd><p>
       Afficher l'emplacement des modules chargeables dynamiquement ou celui que
       le serveur peut parcourir pour les trouver. (D'autres fichiers de données
       dépendant de l'architecture peuvent aussi être installés dans ce
       répertoire.)
      </p></dd><dt><span class="term"><code class="option">--localedir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de support de la locale (c'est une
       chaîne vide si le support de la locale n'a pas été configuré lors de
       la construction de <span class="productname">PostgreSQL</span>).
      </p></dd><dt><span class="term"><code class="option">--mandir</code></span></dt><dd><p>
       Afficher l'emplacement des pages de manuel.
      </p></dd><dt><span class="term"><code class="option">--sharedir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de support qui ne dépendent pas de
       l'architecture.
      </p></dd><dt><span class="term"><code class="option">--sysconfdir</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers de configuration du système.
      </p></dd><dt><span class="term"><code class="option">--pgxs</code></span></dt><dd><p>
       Afficher l'emplacement des fichiers makefile d'extensions.
      </p></dd><dt><span class="term"><code class="option">--configure</code></span></dt><dd><p>
       Afficher les options passées au script <code class="filename">configure</code>
       lors de la configuration de <span class="productname">PostgreSQL</span> en vue
       de sa construction. Cela peut être utilisé pour reproduire une
       configuration identique ou pour trouver les options avec lesquelles un
       paquet binaire a été construit. (Néanmoins, les paquets binaires
       contiennent souvent des correctifs personnalisés par le vendeur.)
       Voir aussi les exemples ci-dessous.
      </p></dd><dt><span class="term"><code class="option">--cc</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CC</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche le
       compilateur C utilisé.
      </p></dd><dt><span class="term"><code class="option">--cppflags</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CPPFLAGS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options du compilateur C nécessaires pour l'exécution du préprocesseur
       (typiquement, les options <code class="literal">-I</code>).
      </p></dd><dt><span class="term"><code class="option">--cflags</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CFLAGS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options du compilateur C.
      </p></dd><dt><span class="term"><code class="option">--cflags_sl</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">CFLAGS_SL</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options supplémentaires du compilateur C utilisées pour
       construire les bibliothèques partagées.
      </p></dd><dt><span class="term"><code class="option">--ldflags</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">LDFLAGS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options de l'éditeur de liens.
      </p></dd><dt><span class="term"><code class="option">--ldflags_ex</code></span></dt><dd><p>
       Afficher la valeur de la variable <code class="varname">LDFLAGS_EX</code>
       utilisée lors de la construction de
       <span class="productname">PostgreSQL</span>. Cela affiche les options de
       l'éditeur de liens uniquement pour la construction des exécutables.
      </p></dd><dt><span class="term"><code class="option">--ldflags_sl</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">LDFLAGS_SL</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Cela affiche les
       options de l'éditeur de liens utilisées pour construire seulement les
       bibliothèques partagées.
      </p></dd><dt><span class="term"><code class="option">--libs</code></span></dt><dd><p>
       Afficher la valeur de la macro <code class="varname">LIBS</code> utilisée lors de la
       construction de <span class="productname">PostgreSQL</span>. Elle contient
       habituellement les options <code class="literal">-l</code> pour les bibliothèques
       externes auxquelles <span class="productname">PostgreSQL</span> est lié.
      </p></dd><dt><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Afficher la version de <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche de l'aide à propos des arguments en ligne de commande avec
       <span class="application">pg_config</span>, puis quitte.
      </p></dd></dl></div><p>

   Si plusieurs options sont données, l'information est affichée dans cet ordre,
   un élément par ligne. Si aucune option n'est donnée, toutes les informations
   disponibles sont affichées avec des étiquettes.
  </p></div><div class="refsect1" id="id-1.9.4.12.7"><h2>Notes</h2><p>
   Les options <code class="option">--docdir</code>, <code class="option">--pkgincludedir</code>,
   <code class="option">--localedir</code>, <code class="option">--mandir</code>,
   <code class="option">--sharedir</code>, <code class="option">--sysconfdir</code>,
   <code class="option">--cc</code>, <code class="option">--cppflags</code>,
   <code class="option">--cflags</code>, <code class="option">--cflags_sl</code>,
   <code class="option">--ldflags</code>, <code class="option">--ldflags_sl</code>
   et <code class="option">--libs</code> sont apparues avec <span class="productname">PostgreSQL</span>
   8.1.
   L'option <code class="option">--htmldir</code> n'est disponible qu'à partir de
   <span class="productname">PostgreSQL</span> 8.4.
   The option <code class="option">--ldflags_ex</code> was added in <span class="productname">PostgreSQL</span> 9.0.
  </p></div><div class="refsect1" id="id-1.9.4.12.8"><h2>Exemple</h2><p>
   Reproduire la configuration de construction de l'installation actuelle
   de PostgreSQL :
   </p><pre class="programlisting">eval ./configure `pg_config --configure`
   </pre><p>
   La sortie de <code class="literal">pg_config --configure</code> contient les guillemets
   du shell de sorte que les arguments contenant des espaces soient
   représentés correctement. Du coup, il est nécessaire d'utiliser
   <code class="literal">eval</code> pour obtenir des résultats corrects.
  </p></div></div></div></body></html>