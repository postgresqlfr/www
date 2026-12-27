---
title: "N.1. Quand les couleurs sont utilisées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="color.html">Support des couleurs</a></span> » <span class="breadcrumb-node">Quand les couleurs sont utilisées</span><div class="supported-versions">Supported Versions: <a href="../18/color-when.html">18</a> / <strong>17</strong> / <a href="../16/color-when.html">16</a> / <a href="../15/color-when.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="color.html" title="Annexe N. Support des couleurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="color.html" title="Annexe N. Support des couleurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="color-which.html" title="N.2. Configurer les couleurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe N. Support des couleurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> N.2. Configurer les couleurs</td></tr></table></div></div>

## N\.1\. Quand les couleurs sont utilisées { id="COLOR-WHEN" }

<div class="pgContent"><p>
   Pour utiliser la sortie colorée, affecter la variable d’environnement
   <code class="envar">PG_COLOR</code><a id="id-1.11.15.4.2.2" class="indexterm"></a>
   comme suit :

   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Si la valeur est <code class="literal">always</code>, alors les couleurs sont
      utilisées.
     </p></li><li class="listitem"><p>
      Si la valeur est <code class="literal">auto</code> et que le flux de sortie
      standard d'erreur est associé à un périphérique terminal, alors la
      couleur est utilisée.
     </p></li><li class="listitem"><p>
      Autrement, la couleur n'est pas utilisée.
     </p></li></ol></div><p>
  </p></div>
