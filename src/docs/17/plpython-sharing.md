---
title: "44.3. Partage de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Partage de données</span><div class="supported-versions">Supported Versions: <a href="../18/plpython-sharing.html">18</a> / <strong>17</strong> / <a href="../16/plpython-sharing.html">16</a> / <a href="../15/plpython-sharing.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-data.html" title="44.2. Valeur des données avec PL/Python">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 44. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-do.html" title="44.4. Blocs de code anonymes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.2. Valeur des données avec PL/Python </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.4. Blocs de code anonymes</td></tr></table></div></div>

## 44\.3\. Partage de données { id="PLPYTHON-SHARING" }

<div class="pgContent"><p>
   Le dictionnaire global <code class="varname">SD</code> est disponible pour stocker
   des données privées entre les appels répétés à la même fonction. Cette
   variable est une donnée statique privée. Le dictionnaire global
   <code class="varname">GD</code> est une donnée publique disponible pour toutes les
   fonctions Python à l'intérieur d'une session. À utiliser avec
   précaution.<a id="id-1.8.11.11.2.3" class="indexterm"></a>
  </p><p>
   Chaque fonction obtient son propre environnement d'exécution dans
   l'interpréteur Python, de façon à ce que les données globales et les
   arguments de fonction provenant de <code class="function">ma_fonction</code> ne soient
   pas disponibles depuis <code class="function">ma_fonction2</code>. L'exception
   concerne les données du dictionnaire <code class="varname">GD</code> comme indiqué
   ci-dessus.
  </p></div>
