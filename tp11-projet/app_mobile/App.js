
import { useState } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TextInput,
  TouchableOpacity,
  ScrollView,
  Switch,
  ActivityIndicator,
} from 'react-native';

import { API } from './src/config';
import { predire } from './src/service';

export default function App() {
  const [montant, setMontant] = useState('1800');
  const [anciennete, setAnciennete] = useState('30');
  const [freq, setFreq] = useState('4');
  const [nuit, setNuit] = useState(true);

  const [chargement, setChargement] = useState(false);
  const [resultat, setResultat] = useState(null);
  const [erreur, setErreur] = useState('');

  async function lancerPrediction() {
    setErreur('');
    setResultat(null);

    const transaction = {
      montant: Number(montant),
      anciennete: Number(anciennete),
      freq_24h: Number(freq),
      nuit: nuit ? 1 : 0,
    };

    if (
      !montant.trim() ||
      !anciennete.trim() ||
      !freq.trim() ||
      !Number.isFinite(transaction.montant) ||
      !Number.isFinite(transaction.anciennete) ||
      !Number.isFinite(transaction.freq_24h) ||
      transaction.montant < 0 ||
      transaction.anciennete < 0 ||
      transaction.freq_24h < 0
    ) {
      setErreur('Veuillez saisir des valeurs numériques valides.');
      return;
    }

    setChargement(true);

    try {
      const reponse = await predire(API, transaction);
      setResultat(reponse);
    } catch (e) {
      setErreur(e.message);
    } finally {
      setChargement(false);
    }
  }

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.titre}>FraudDetect</Text>
      <Text style={styles.sousTitre}>
        Détection intelligente des transactions frauduleuses
      </Text>

      <View style={styles.carte}>
        <Text style={styles.section}>Informations de la transaction</Text>

        <Text style={styles.label}>Montant de la transaction</Text>
        <TextInput
          style={styles.input}
          value={montant}
          onChangeText={setMontant}
          keyboardType="decimal-pad"
          placeholder="Exemple : 1800"
        />

        <Text style={styles.label}>Ancienneté du client</Text>
        <TextInput
          style={styles.input}
          value={anciennete}
          onChangeText={setAnciennete}
          keyboardType="numeric"
          placeholder="Exemple : 30"
        />

        <Text style={styles.label}>
          Nombre de transactions sur 24 h
        </Text>
        <TextInput
          style={styles.input}
          value={freq}
          onChangeText={setFreq}
          keyboardType="numeric"
          placeholder="Exemple : 4"
        />

        <View style={styles.ligne}>
          <Text style={styles.label}>Transaction effectuée la nuit</Text>
          <Switch value={nuit} onValueChange={setNuit} />
        </View>

        <TouchableOpacity
          style={styles.bouton}
          onPress={lancerPrediction}
          disabled={chargement}
        >
          {chargement ? (
            <ActivityIndicator color="#fff" />
          ) : (
            <Text style={styles.texteBouton}>Analyser la transaction</Text>
          )}
        </TouchableOpacity>
      </View>

      {erreur !== '' && (
        <View style={styles.erreur}>
          <Text style={styles.texteErreur}>{erreur}</Text>
        </View>
      )}

      {resultat && (
        <View style={styles.resultat}>
          <Text style={styles.section}>Résultat de l'analyse</Text>

          <Text style={styles.statut}>
            {resultat.fraude
              ? '⚠️ Fraude détectée'
              : '✓ Transaction normale'}
          </Text>

          <Text style={styles.probabilite}>
            Probabilité :{' '}
            {(Number(resultat.probabilite) * 100).toFixed(2)} %
          </Text>

          <Text style={styles.detail}>
            Version du modèle : {resultat.version_modele}
          </Text>
        </View>
      )}

      <Text style={styles.pied}>Projet TP11 — Application mobile IA</Text>
    </ScrollView>
  );
}

const styles = StyleSheet.create({
  container: {
    flexGrow: 1,
    backgroundColor: '#F3F6FB',
    padding: 24,
    paddingTop: 65,
  },
  titre: {
    fontSize: 30,
    fontWeight: 'bold',
    color: '#173B70',
    textAlign: 'center',
  },
  sousTitre: {
    fontSize: 14,
    color: '#65758B',
    textAlign: 'center',
    marginTop: 8,
    marginBottom: 30,
  },
  carte: {
    backgroundColor: '#FFFFFF',
    padding: 22,
    borderRadius: 16,
    elevation: 3,
  },
  section: {
    fontSize: 19,
    fontWeight: 'bold',
    color: '#173B70',
    marginBottom: 20,
  },
  label: {
    fontSize: 14,
    fontWeight: '600',
    color: '#34445A',
    marginBottom: 8,
    marginTop: 12,
  },
  input: {
    backgroundColor: '#F5F7FA',
    borderWidth: 1,
    borderColor: '#DCE3ED',
    borderRadius: 9,
    padding: 13,
    fontSize: 16,
  },
  ligne: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginTop: 15,
    marginBottom: 20,
  },
  bouton: {
    backgroundColor: '#2457A7',
    padding: 16,
    borderRadius: 10,
    alignItems: 'center',
    marginTop: 15,
  },
  texteBouton: {
    color: '#FFFFFF',
    fontSize: 16,
    fontWeight: 'bold',
  },
  erreur: {
    backgroundColor: '#FDE8E8',
    padding: 15,
    borderRadius: 10,
    marginTop: 20,
  },
  texteErreur: {
    color: '#B42318',
  },
  resultat: {
    backgroundColor: '#FFFFFF',
    padding: 22,
    borderRadius: 16,
    marginTop: 20,
    elevation: 3,
  },
  statut: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#173B70',
    marginBottom: 12,
  },
  probabilite: {
    fontSize: 17,
    color: '#34445A',
    marginBottom: 10,
  },
  detail: {
    fontSize: 13,
    color: '#65758B',
  },
  pied: {
    textAlign: 'center',
    color: '#8793A5',
    marginTop: 30,
    marginBottom: 20,
  },
});
