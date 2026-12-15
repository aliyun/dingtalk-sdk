// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkyida_2_0.models;

import com.aliyun.tea.*;

public class GetUploadCredentialResponseBody extends TeaModel {
    @NameInMap("result")
    public GetUploadCredentialResponseBodyResult result;

    @NameInMap("success")
    public Boolean success;

    public static GetUploadCredentialResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetUploadCredentialResponseBody self = new GetUploadCredentialResponseBody();
        return TeaModel.build(map, self);
    }

    public GetUploadCredentialResponseBody setResult(GetUploadCredentialResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetUploadCredentialResponseBodyResult getResult() {
        return this.result;
    }

    public GetUploadCredentialResponseBody setSuccess(Boolean success) {
        this.success = success;
        return this;
    }
    public Boolean getSuccess() {
        return this.success;
    }

    public static class GetUploadCredentialResponseBodyResult extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>LTAI5tXXXXXXXXXXXXXX</p>
         */
        @NameInMap("accessid")
        public String accessid;

        /**
         * <strong>example:</strong>
         * <p>APP_HXXXXXXXXXXXXX</p>
         */
        @NameInMap("appType")
        public String appType;

        /**
         * <strong>example:</strong>
         * <p>1763870000</p>
         */
        @NameInMap("expire")
        public String expire;

        /**
         * <strong>example:</strong>
         * <p>合同附件.pdf</p>
         */
        @NameInMap("fileName")
        public String fileName;

        /**
         * <strong>example:</strong>
         * <p>n</p>
         */
        @NameInMap("headerEnabled")
        public String headerEnabled;

        @NameInMap("headers")
        public java.util.Map<String, ?> headers;

        /**
         * <strong>example:</strong>
         * <p><a href="https://dingding-yida-demo.oss-cn-zhangjiakou.aliyuncs.com">https://dingding-yida-demo.oss-cn-zhangjiakou.aliyuncs.com</a></p>
         */
        @NameInMap("host")
        public String host;

        /**
         * <strong>example:</strong>
         * <p>APP_HXXXXXXXXXXXXX_3f2a9c1e7b4d4e8f9a0b1c2d3e4f5a6b.pdf</p>
         */
        @NameInMap("objectName")
        public String objectName;

        /**
         * <strong>example:</strong>
         * <p>ALIYUN</p>
         */
        @NameInMap("ossType")
        public String ossType;

        /**
         * <strong>example:</strong>
         * <p>eyJleHBpcmF0aW9uIjoiMjAyNi0xMS0yM1QxMjozMDowMC4wMDBaIi...</p>
         */
        @NameInMap("policy")
        public String policy;

        @NameInMap("privateNetwork")
        public Boolean privateNetwork;

        /**
         * <strong>example:</strong>
         * <p>Xk9vQ2xXXXXXXXXXXXXXXXXXXXX=</p>
         */
        @NameInMap("signature")
        public String signature;

        /**
         * <strong>example:</strong>
         * <p>eyJhcHBUeXBlIjoiQVBQX1BCS1QwTUZCRUJURE84VDdTTFZQIi4uLn0.c2lnbmF0dXJl</p>
         */
        @NameInMap("uploadToken")
        public String uploadToken;

        public static GetUploadCredentialResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetUploadCredentialResponseBodyResult self = new GetUploadCredentialResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetUploadCredentialResponseBodyResult setAccessid(String accessid) {
            this.accessid = accessid;
            return this;
        }
        public String getAccessid() {
            return this.accessid;
        }

        public GetUploadCredentialResponseBodyResult setAppType(String appType) {
            this.appType = appType;
            return this;
        }
        public String getAppType() {
            return this.appType;
        }

        public GetUploadCredentialResponseBodyResult setExpire(String expire) {
            this.expire = expire;
            return this;
        }
        public String getExpire() {
            return this.expire;
        }

        public GetUploadCredentialResponseBodyResult setFileName(String fileName) {
            this.fileName = fileName;
            return this;
        }
        public String getFileName() {
            return this.fileName;
        }

        public GetUploadCredentialResponseBodyResult setHeaderEnabled(String headerEnabled) {
            this.headerEnabled = headerEnabled;
            return this;
        }
        public String getHeaderEnabled() {
            return this.headerEnabled;
        }

        public GetUploadCredentialResponseBodyResult setHeaders(java.util.Map<String, ?> headers) {
            this.headers = headers;
            return this;
        }
        public java.util.Map<String, ?> getHeaders() {
            return this.headers;
        }

        public GetUploadCredentialResponseBodyResult setHost(String host) {
            this.host = host;
            return this;
        }
        public String getHost() {
            return this.host;
        }

        public GetUploadCredentialResponseBodyResult setObjectName(String objectName) {
            this.objectName = objectName;
            return this;
        }
        public String getObjectName() {
            return this.objectName;
        }

        public GetUploadCredentialResponseBodyResult setOssType(String ossType) {
            this.ossType = ossType;
            return this;
        }
        public String getOssType() {
            return this.ossType;
        }

        public GetUploadCredentialResponseBodyResult setPolicy(String policy) {
            this.policy = policy;
            return this;
        }
        public String getPolicy() {
            return this.policy;
        }

        public GetUploadCredentialResponseBodyResult setPrivateNetwork(Boolean privateNetwork) {
            this.privateNetwork = privateNetwork;
            return this;
        }
        public Boolean getPrivateNetwork() {
            return this.privateNetwork;
        }

        public GetUploadCredentialResponseBodyResult setSignature(String signature) {
            this.signature = signature;
            return this;
        }
        public String getSignature() {
            return this.signature;
        }

        public GetUploadCredentialResponseBodyResult setUploadToken(String uploadToken) {
            this.uploadToken = uploadToken;
            return this;
        }
        public String getUploadToken() {
            return this.uploadToken;
        }

    }

}
