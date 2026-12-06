'''
  Copyright (C) 2025  Linked Ideal LLC.[https://linked-ideal.com/]
 
  This program is free software: you can redistribute it and/or modify
  it under the terms of the GNU Affero General Public License as
  published by the Free Software Foundation, version 3.
 
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  GNU Affero General Public License for more details.
 
  You should have received a copy of the GNU Affero General Public License
  along with this program.  If not, see <http://www.gnu.org/licenses/>.
'''

import base64
from pathlib import Path
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

class RsaUtils():
    def encrypt(self, plain_text: str, public_key_path: str = "public_key.pem") -> str:
        # 1. 公開鍵（PEM形式）の読み込み
        pem_data = Path(public_key_path).read_bytes()
        public_key = serialization.load_pem_public_key(pem_data)

        # 2. 暗号化（OpenSSL / Scala と同じ OAEP + SHA-256 + MGF1(SHA-256)）
        encrypted_bytes = public_key.encrypt(
            plain_text.encode("utf-8"),
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None,
            ),
        )

        # 3. Base64エンコード（改行なし1行）
        return base64.b64encode(encrypted_bytes).decode("ascii")

    def decrypt(self, encrypted_b64: str, private_key_path: str = "private_key.pem") -> str:
        # 1. 秘密鍵（PKCS#8 PEM形式）の読み込み
        pem_data = Path(private_key_path).read_bytes()
        private_key = serialization.load_pem_private_key(pem_data, password=None)

        # 2. Base64デコード（前後の空白や改行を除去）
        encrypted_bytes = base64.b64decode(encrypted_b64.strip())

        # 3. 復号（OAEP + SHA-256 + MGF1(SHA-256)）
        decrypted_bytes = private_key.decrypt(
            encrypted_bytes,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None,
            ),
        )

        return decrypted_bytes.decode("utf-8")

