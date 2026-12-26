<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>56.1. Formatage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="source.html" title="Chapitre 56. Conventions de codage pour PostgreSQL" /><link rel="next" href="error-message-reporting.html" title="56.2. Reporter les erreurs dans le serveur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="source.html">Conventions de codage pour PostgreSQL</a></span> » <span class="breadcrumb-node">Formatage</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="source.html" title="Chapitre 56. Conventions de codage pour PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="source.html" title="Chapitre 56. Conventions de codage pour PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="error-message-reporting.html" title="56.2. Reporter les erreurs dans le serveur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 56. Conventions de codage pour PostgreSQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 56.2. Reporter les erreurs dans le serveur</td></tr></table></div><div class="sect1" id="SOURCE-FORMAT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">56.1. Formatage <a href="#SOURCE-FORMAT" class="id_link">#</a></h2></div></div></div><p>
   Le formatage du code source utilise un espacement de quatre colonnes
   pour les tabulations, avec préservation de celles-ci
   (c'est-à-dire que les tabulations ne sont pas converties en
   espaces). Chaque niveau logique d'indentation est une tabulation
   supplémentaire.
  </p><p>
   Les règles de disposition (positionnement des parenthèses, etc.) suivent
   les conventions BSD. En particulier, les accolades pour les blocs de
   contrôle <code class="literal">if</code>, <code class="literal">while</code>,
   <code class="literal">switch</code>, etc. ont leur propre ligne.
  </p><p>
   Limiter la longueur des lignes pour que le code soit lisible avec une
   fenêtre de 80 colonnes. (Cela ne signifie pas que vous ne devez jamais
   dépasser 80 colonnes. Par exemple, diviser un long message d'erreur en
   plusieurs morceaux arbitraires pour respecter la consigne des 80 colonnes
   ne sera probablement pas un grand gain en lisibilité.)
  </p><p>
   Pour maintenir un style de codage cohérent, ne pas utiliser les
   commentaires style C++ (<code class="literal">//</code>).
   <span class="application">pgindent</span> les remplacera par <code class="literal">/* ...
    */</code>.
  </p><p>
   Le style préféré pour les blocs multilignes de commentaires est :
   </p><pre class="programlisting">
/*
 * le commentaire commence ici
 * et continue ici
 */
   </pre><p>
   Notez que les blocs de commentaire commençant en colonne 1 seront préservés
   par <span class="application">pgindent</span>, mais qu'il déplacera (au niveau de
   la colonne) les blocs de commentaires indentés comme tout autre texte. Si
   vous voulez préserver les retours à la ligne dans un bloc indenté, ajoutez
   des tirets comme ceci :
   </p><pre class="programlisting">
    /*----------
     * le commentaire commence ici
     * et continue ici
     *----------
     */
   </pre><p>
  </p><p>
   Bien que les correctifs (patchs) soumis ne soient absolument pas tenus de
   suivre ces règles de formatage, il est recommandé de le faire. Le
   code est passé dans <span class="application">pgindent</span> avant la sortie de
   la prochaine version, donc il n'y a pas de raison de l'écrire avec une autre
   convention de formatage.
   Une bonne règle pour les correctifs est de <span class="quote">« <span class="quote">faire en sorte que le
    nouveau code ressemble au code existant qui l'entoure</span> »</span>.
  </p><p>
   Le répertoire <code class="filename">src/tools/editors</code> contient des fichiers d'exemples
   de configuration qui peuvent être employés avec les éditeurs <span class="productname">Emacs</span>,
   <span class="productname">xemacs</span> ou <span class="productname">vim</span>
   pour valider que le format du code écrit respecte ces conventions.
  </p><p>
   Si vous voulez exécuter <span class="application">pgindent</span> localement pour
   aider à rendre votre code plus proche du style du projet, voir le répertoire
   <code class="filename">src/tools/pgindent</code>.
  </p><p>
   Les outils de parcours de texte <span class="application">more</span> et
   <span class="application">less</span> peuvent être appelés de la manière
   suivante :
   </p><pre class="programlisting">more -x4
less -x4
   </pre><p>
   pour qu'ils affichent correctement les tabulations.
  </p></div></div></body></html>