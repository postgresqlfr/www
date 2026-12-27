---
title: "44.4. Blocs de code anonymes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Blocs de code anonymes</span><div class="supported-versions">Supported Versions: <a href="../18/plpython-do.html">18</a> / <strong>17</strong> / <a href="../16/plpython-do.html">16</a> / <a href="../15/plpython-do.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-sharing.html" title="44.3. Partage de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 44. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-trigger.html" title="44.5. Fonctions de triggers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.3. Partage de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.5. Fonctions de triggers</td></tr></table></div></div>

## 44\.4\. Blocs de code anonymes { id="PLPYTHON-DO" }

<div class="pgContent"><p>
   PL/Python accepte aussi les blocs de code anonymes appelés avec
   l'instruction <a class="xref" href="sql-do.html" title="DO"><span class="refentrytitle">DO</span></a> :

   </p><pre class="programlisting">
DO $$
    # Code PL/Python
$$ LANGUAGE plpython3u;
   </pre><p>

   Un bloc de code anonyme ne reçoit aucun argument et, quelque soit la valeur
   renvoyée, elle est ignorée. Sinon, ce bloc se comporte exactement comme
   n'importe quelle fonction.
  </p></div>
