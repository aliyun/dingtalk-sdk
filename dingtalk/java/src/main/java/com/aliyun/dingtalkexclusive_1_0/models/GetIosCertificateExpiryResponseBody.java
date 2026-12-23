// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class GetIosCertificateExpiryResponseBody extends TeaModel {
    @NameInMap("dingOpenErrcode")
    public Integer dingOpenErrcode;

    @NameInMap("errorMsg")
    public String errorMsg;

    @NameInMap("result")
    public GetIosCertificateExpiryResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static GetIosCertificateExpiryResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetIosCertificateExpiryResponseBody self = new GetIosCertificateExpiryResponseBody();
        return TeaModel.build(map, self);
    }

    public GetIosCertificateExpiryResponseBody setDingOpenErrcode(Integer dingOpenErrcode) {
        this.dingOpenErrcode = dingOpenErrcode;
        return this;
    }
    public Integer getDingOpenErrcode() {
        return this.dingOpenErrcode;
    }

    public GetIosCertificateExpiryResponseBody setErrorMsg(String errorMsg) {
        this.errorMsg = errorMsg;
        return this;
    }
    public String getErrorMsg() {
        return this.errorMsg;
    }

    public GetIosCertificateExpiryResponseBody setResult(GetIosCertificateExpiryResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetIosCertificateExpiryResponseBodyResult getResult() {
        return this.result;
    }

    public GetIosCertificateExpiryResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class GetIosCertificateExpiryResponseBodyResultCertificates extends TeaModel {
        @NameInMap("certificateKey")
        public String certificateKey;

        @NameInMap("expiresAtMillis")
        public Long expiresAtMillis;

        public static GetIosCertificateExpiryResponseBodyResultCertificates build(java.util.Map<String, ?> map) throws Exception {
            GetIosCertificateExpiryResponseBodyResultCertificates self = new GetIosCertificateExpiryResponseBodyResultCertificates();
            return TeaModel.build(map, self);
        }

        public GetIosCertificateExpiryResponseBodyResultCertificates setCertificateKey(String certificateKey) {
            this.certificateKey = certificateKey;
            return this;
        }
        public String getCertificateKey() {
            return this.certificateKey;
        }

        public GetIosCertificateExpiryResponseBodyResultCertificates setExpiresAtMillis(Long expiresAtMillis) {
            this.expiresAtMillis = expiresAtMillis;
            return this;
        }
        public Long getExpiresAtMillis() {
            return this.expiresAtMillis;
        }

    }

    public static class GetIosCertificateExpiryResponseBodyResult extends TeaModel {
        @NameInMap("certificates")
        public java.util.List<GetIosCertificateExpiryResponseBodyResultCertificates> certificates;

        @NameInMap("refreshedAtMillis")
        public Long refreshedAtMillis;

        public static GetIosCertificateExpiryResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetIosCertificateExpiryResponseBodyResult self = new GetIosCertificateExpiryResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetIosCertificateExpiryResponseBodyResult setCertificates(java.util.List<GetIosCertificateExpiryResponseBodyResultCertificates> certificates) {
            this.certificates = certificates;
            return this;
        }
        public java.util.List<GetIosCertificateExpiryResponseBodyResultCertificates> getCertificates() {
            return this.certificates;
        }

        public GetIosCertificateExpiryResponseBodyResult setRefreshedAtMillis(Long refreshedAtMillis) {
            this.refreshedAtMillis = refreshedAtMillis;
            return this;
        }
        public Long getRefreshedAtMillis() {
            return this.refreshedAtMillis;
        }

    }

}
