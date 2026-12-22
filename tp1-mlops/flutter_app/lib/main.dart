import 'package:flutter/material.dart';
import 'service_fraude.dart';

void main() {
  runApp(const ApplicationFraude());
}

class ApplicationFraude extends StatelessWidget {
  const ApplicationFraude({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Détection de fraude',
      theme: ThemeData(
        colorSchemeSeed: Colors.indigo,
        useMaterial3: true,
      ),
      home: const PageFraude(),
    );
  }
}

class PageFraude extends StatefulWidget {
  const PageFraude({super.key});

  @override
  State<PageFraude> createState() => _PageFraudeState();
}

class _PageFraudeState extends State<PageFraude> {
  final montantController = TextEditingController();
  final ancienneteController = TextEditingController();
  final frequenceController = TextEditingController();

  bool nuit = false;
  bool chargement = false;
  Map<String, dynamic>? resultat;
  String? erreur;

  Future<void> lancerPrediction() async {
    final montant = double.tryParse(montantController.text);
    final anciennete = int.tryParse(ancienneteController.text);
    final frequence = int.tryParse(frequenceController.text);

    if (montant == null || anciennete == null || frequence == null ||
        montant < 0 || anciennete < 0 || frequence < 0) {
      setState(() {
        erreur = 'Veuillez saisir des valeurs numériques positives.';
        resultat = null;
      });
      return;
    }

    setState(() {
      chargement = true;
      erreur = null;
      resultat = null;
    });

    try {
      final reponse = await ServiceFraude.predire(
        montant: montant,
        anciennete: anciennete,
        freq24h: frequence,
        nuit: nuit ? 1 : 0,
      );

      if (!mounted) return;
      setState(() {
        resultat = reponse;
        chargement = false;
      });
    } catch (e) {
      if (!mounted) return;
      setState(() {
        erreur = e.toString();
        chargement = false;
      });
    }
  }

  @override
  void dispose() {
    montantController.dispose();
    ancienneteController.dispose();
    frequenceController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Détection de fraude'),
        centerTitle: true,
      ),
      body: Center(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 500),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Icon(Icons.security, size: 65, color: Colors.indigo),
                const SizedBox(height: 12),
                const Text(
                  'Analyse d’une transaction',
                  textAlign: TextAlign.center,
                  style: TextStyle(fontSize: 23, fontWeight: FontWeight.bold),
                ),
                const SizedBox(height: 25),
                TextField(
                  controller: montantController,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  decoration: const InputDecoration(
                    labelText: 'Montant de la transaction',
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.attach_money),
                  ),
                ),
                const SizedBox(height: 15),
                TextField(
                  controller: ancienneteController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: 'Ancienneté du client',
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.person),
                  ),
                ),
                const SizedBox(height: 15),
                TextField(
                  controller: frequenceController,
                  keyboardType: TextInputType.number,
                  decoration: const InputDecoration(
                    labelText: 'Fréquence des transactions (24 h)',
                    border: OutlineInputBorder(),
                    prefixIcon: Icon(Icons.repeat),
                  ),
                ),
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  title: const Text('Transaction effectuée la nuit'),
                  value: nuit,
                  onChanged: (value) => setState(() => nuit = value),
                ),
                const SizedBox(height: 15),
                FilledButton.icon(
                  onPressed: chargement ? null : lancerPrediction,
                  icon: const Icon(Icons.search),
                  label: const Text('Analyser la transaction'),
                ),
                if (chargement) ...[
                  const SizedBox(height: 20),
                  const Center(child: CircularProgressIndicator()),
                ],
                if (erreur != null) ...[
                  const SizedBox(height: 20),
                  Text(erreur!, style: const TextStyle(color: Colors.red)),
                ],
                if (resultat != null) ...[
                  const SizedBox(height: 20),
                  Card(
                    child: Padding(
                      padding: const EdgeInsets.all(18),
                      child: Column(
                        children: [
                          const Text(
                            'Résultat de l’analyse',
                            style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                          ),
                          const SizedBox(height: 12),
                          Text(
                            resultat!['fraude'] == true
                                ? 'Fraude détectée'
                                : 'Aucune fraude détectée',
                            style: TextStyle(
                              fontSize: 20,
                              fontWeight: FontWeight.bold,
                              color: resultat!['fraude'] == true
                                  ? Colors.red
                                  : Colors.green,
                            ),
                          ),
                          Text('Probabilité : ${resultat!['probabilite']}'),
                          Text('Version : ${resultat!['version']}'),
                          Text('Hôte : ${resultat!['hote']}'),
                        ],
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
        ),
      ),
    );
  }
}
