<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ecpg</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="app-dropuser.html" title="dropuser" /><link rel="next" href="app-pgamcheck.html" title="pg_amcheck" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">ecpg</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-dropuser.html" title="dropuser">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgamcheck.html" title="pg_amcheck">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">dropuser</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_amcheck</span></td></tr></table></div><div class="refentry" id="APP-ECPG"><div class="titlepage"></div><a id="id-1.9.4.8.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle"><span class="application">ecpg</span></span></h2><p><span class="application">ecpg</span> — Préprocesseur C pour le SQL embarqué</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><div class="cmdsynopsis"><p id="id-1.9.4.8.4.1"><code class="command">ecpg</code> [<em class="replaceable"><code>option</code></em>...]  <em class="replaceable"><code>fichier</code></em>... </p></div></div><div class="refsect1" id="APP-ECPG-DESCRIPTION"><h2>Description</h2><p>
   <code class="command">ecpg</code> est le préprocesseur du SQL embarqué pour les
   programmes écrits en C. Il convertit des programmes écrits en C contenant des instructions SQL
   embarqué en code C normal. Pour se faire, les appels au SQL sont remplacés par des
   appels spéciaux de fonctions. Les fichiers en sortie peuvent être traités
   par n'importe quel compilateur C.
  </p><p>
   <code class="command">ecpg</code> convertit chaque fichier en entrée, donné sur la
   ligne de commande, en un fichier C correspondant. Si le nom d'un fichier en
   entrée n'a pas d'extension, <code class="filename">.pgc</code> est supposé.
   L'extension du fichier sera remplacée par <code class="filename">.c</code> pour
   construire le nom du fichier en sortie. Mais ce nom peut aussi être
   surchargé en utilisant l'option <code class="option">-o</code>.
  </p><p>
   Si un nom de fichier en entrée est simplement <code class="literal">-</code>,
   <code class="command">ecpg</code> lit le source du programme à partir de l'entrée
   standard (et écrit sur la sortie standard, sauf si ce comportement est
   surchargé avec l'option <code class="option">-o</code>).
  </p><p>
   Cette page de référence ne décrit pas le langage SQL embarqué.
   Voir <a class="xref" href="ecpg.html" title="Chapitre 36. ECPG -- SQL embarqué en C">Chapitre 36</a> pour plus d'informations sur ce thème.
  </p></div><div class="refsect1" id="id-1.9.4.8.6"><h2>Options</h2><p>
   <code class="command">ecpg</code> accepte les arguments suivants en ligne de
   commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-c</code></span></dt><dd><p>
       Engendre automatiquement du code C à partir de code SQL. Actuellement,
       cela fonctionne pour <code class="literal">EXEC SQL TYPE</code>.
      </p></dd><dt><span class="term"><code class="option">-C <em class="replaceable"><code>mode</code></em></code></span></dt><dd><p>
       Initialise un mode de compatibilité. <em class="replaceable"><code>mode</code></em>
       peut être <code class="literal">INFORMIX</code>, <code class="literal">INFORMIX_SE</code>
       ou <code class="literal">ORACLE</code>.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>symbole</code></em>[=<em class="replaceable"><code>valeur</code></em>]</code></span></dt><dd><p>
       Définit un symbole du préprocesseur, tout comme la directive
       <code class="command">EXEC SQL DEFINE</code> directive. Si aucune
       <em class="replaceable"><code>valeur</code></em> n'a été indiqué, le symbole
       est défini avec la valeur <code class="literal">1</code>.
      </p></dd><dt><span class="term"><code class="option">-h</code></span></dt><dd><p>
       Traite les fichiers d'en-tête. Quand cette option est utilisée,
       l'extension du fichier en sortie devient <code class="literal">.h</code>, et non
       pas <code class="literal">.c</code>, et l'extension par défaut du fichier en
       entrée est <code class="literal">.pgh</code>, et non pas <code class="literal">.pgc</code>.
       De plus, l'option <code class="option">-c</code> est forcée.
      </p></dd><dt><span class="term"><code class="option">-i</code></span></dt><dd><p>
       Les fichiers d'en-tête du système sont également analysés.
      </p></dd><dt><span class="term"><code class="option">-I <em class="replaceable"><code>répertoire</code></em></code></span></dt><dd><p>
       Spécifie un chemin d'inclusion supplémentaire, utilisé pour trouver les
       fichiers inclus via <code class="literal">EXEC SQL INCLUDE</code>. Par défaut, il
       s'agit de <code class="filename">.</code> (répertoire courant),
       <code class="filename">/usr/local/include</code>, du répertoire de fichiers entêtes de
       <span class="productname">PostgreSQL</span> défini à la compilation (par défaut :
       <code class="filename">/usr/local/pgsql/include</code>), puis de
       <code class="filename">/usr/include</code>, dans cet ordre.
      </p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
       Indique le nom du fichier de sortie, <em class="replaceable"><code>nom_fichier</code></em>,
       utilisé par <code class="command">ecpg</code>.
       Écrire <code class="literal">-o -</code> pour envoyer toute la sortie sur la
       sortie standard.
      </p></dd><dt><span class="term"><code class="option">-r <em class="replaceable"><code>option</code></em></code></span></dt><dd><p>
       Sélectionne un comportement en exécution. <em class="replaceable"><code>option</code></em>
       peut avoir une des valeurs suivantes :
       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">no_indicator</code></span></dt><dd><p>
           Ne pas utiliser d'indicateurs mais utiliser à la place des valeurs
           spéciales pour représenter les valeurs NULL. Historiquement, certaines
           bases de données utilisent cette approche.
          </p></dd><dt><span class="term"><code class="option">prepare</code></span></dt><dd><p>
           Préparer toutes les instructions avant de les utiliser. Libecpg
           conservera un cache d'instructions préparées et réutilisera une
           instruction si elle est de nouveau exécutée. Si le cache est plein,
           libecpg libérera l'instruction la moins utilisée.
          </p></dd><dt><span class="term"><code class="option">questionmarks</code></span></dt><dd><p>
           Autoriser les points d'interrogation comme marqueur pour des raisons
           de compatibilité. C'était la valeur par défaut il y a longtemps.
          </p></dd></dl></div><p>
      </p></dd><dt><span class="term"><code class="option">-t</code></span></dt><dd><p>
       Active la validation automatique (autocommit) des transactions. Dans ce
       mode, chaque commande SQL est validée automatiquement, sauf si elle est à
       l'intérieur d'un bloc de transaction explicite. Dans le mode par défaut,
       les commandes ne sont validées qu'à l'exécution de
       <code class="command">EXEC SQL COMMIT</code>.
      </p></dd><dt><span class="term"><code class="option">-v</code></span></dt><dd><p>
       Affiche des informations supplémentaires dont la version et
       le chemin des entêtes.
      </p></dd><dt><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">ecpg</span> et quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">ecpg</span> et quitte.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.4.8.7"><h2>Notes</h2><p>
   Lors de la compilation de fichiers C prétraités, le compilateur a
   besoin de trouver les fichiers d'en-tête <span class="application">ECPG</span>
   dans le répertoire des entêtes de <span class="productname">PostgreSQL</span>. De ce fait, il
   faut généralement utiliser l'option <code class="option">-I</code> lors de l'appel du
   compilateur (c'est-à-dire <code class="literal">-I/usr/local/pgsql/include</code>).
  </p><p>
   Les programmes C qui utilisent du SQL embarqué doivent être liés
   avec la bibliothèque <code class="filename">libecpg</code>. Cela peut peut être
   effectué, par exemple, en utilisant
   les options de l'éditeur de liens <code class="literal">-L/usr/local/pgsql/lib -lecpg</code>.
  </p><p>
   La valeur réelle des répertoires, fonction de l'installation, peut
   être obtenue par l'utilisation de la commande <a class="xref" href="app-pgconfig.html" title="pg_config"><span class="refentrytitle"><span class="application">pg_config</span></span></a>.
  </p></div><div class="refsect1" id="id-1.9.4.8.8"><h2>Exemples</h2><p>
   Soit un fichier source C contenant du SQL embarqué nommé
   <code class="filename">prog1.pgc</code>. Il peut être transformé en programme exécutable à l'aide des commandes suivantes :
   </p><pre class="programlisting">ecpg prog1.pgc
cc -I/usr/local/pgsql/include -c prog1.c
cc -o prog1 prog1.o -L/usr/local/pgsql/lib -lecpg
   </pre><p>
  </p></div></div></div></body></html>