// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkexclusive_1_0.Models
{
    public class GetIosCertificateExpiryResponseBody : TeaModel {
        [NameInMap("dingOpenErrcode")]
        [Validation(Required=false)]
        public int? DingOpenErrcode { get; set; }

        [NameInMap("errorMsg")]
        [Validation(Required=false)]
        public string ErrorMsg { get; set; }

        [NameInMap("result")]
        [Validation(Required=false)]
        public GetIosCertificateExpiryResponseBodyResult Result { get; set; }
        public class GetIosCertificateExpiryResponseBodyResult : TeaModel {
            [NameInMap("certificates")]
            [Validation(Required=false)]
            public List<GetIosCertificateExpiryResponseBodyResultCertificates> Certificates { get; set; }
            public class GetIosCertificateExpiryResponseBodyResultCertificates : TeaModel {
                [NameInMap("certificateKey")]
                [Validation(Required=false)]
                public string CertificateKey { get; set; }

                [NameInMap("expiresAtMillis")]
                [Validation(Required=false)]
                public long? ExpiresAtMillis { get; set; }

            }

            [NameInMap("refreshedAtMillis")]
            [Validation(Required=false)]
            public long? RefreshedAtMillis { get; set; }

        }

        [NameInMap("success")]
        [Validation(Required=false)]
        public bool? Success { get; set; }

    }

}
