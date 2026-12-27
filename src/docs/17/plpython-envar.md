---
title: "44.11. Variables d'environnement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Variables d'environnement</span><div class="supported-versions">Supported Versions: <a href="../18/plpython-envar.html">18</a> / <strong>17</strong> / <a href="../16/plpython-envar.html">16</a> / <a href="../15/plpython-envar.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-python23.html" title="44.10. Python 2 versus Python 3">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 44. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi.html" title="Chapitre 45. Interface de programmation serveur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.10. Python 2 versus Python 3 </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 45. Interface de programmation serveur</td></tr></table></div></div>

## 44\.11\. Variables d'environnement { id="PLPYTHON-ENVAR" }

<div class="pgContent"><p>
   Certaines des variables d'environnement qui sont acceptées par
   l'interpréteur Python peuvent aussi être utilisées pour modifier le
   comportement de PL/Python. Elles doivent être configurées dans
   l'environnement du processus serveur PostgreSQL principal, par exemple dans
   le script de démarrage. Les variables d'environnement disponibles dépendent
   de la version de Python ; voir la documentation de Python pour les
   détails. Au moment de l'écriture de ce chapitre, les variables
   d'environnement suivantes avaient un comportement sur PL/Python, à
   condition d'utiliser une version adéquate de Python :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p><code class="envar">PYTHONHOME</code></p></li><li class="listitem"><p><code class="envar">PYTHONPATH</code></p></li><li class="listitem"><p><code class="envar">PYTHONY2K</code></p></li><li class="listitem"><p><code class="envar">PYTHONOPTIMIZE</code></p></li><li class="listitem"><p><code class="envar">PYTHONDEBUG</code></p></li><li class="listitem"><p><code class="envar">PYTHONVERBOSE</code></p></li><li class="listitem"><p><code class="envar">PYTHONCASEOK</code></p></li><li class="listitem"><p><code class="envar">PYTHONDONTWRITEBYTECODE</code></p></li><li class="listitem"><p><code class="envar">PYTHONIOENCODING</code></p></li><li class="listitem"><p><code class="envar">PYTHONUSERBASE</code></p></li><li class="listitem"><p><code class="envar">PYTHONHASHSEED</code></p></li></ul></div><p>

   (Cela semble être un détail d'implémentation de Python, en dehors du
   contrôle de PL/Python, qui fait que certaines variables d'environnement
   listées dans la page man de <code class="command">python</code> sont seulement
   utilisables avec l'interpréteur en ligne de commande et non avec
   un interpréteur Python embarqué.)
  </p></div>
