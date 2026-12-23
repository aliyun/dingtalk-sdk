// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class GetIosCertificateExpiryResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetIosCertificateExpiryResponseBody body;

    public static GetIosCertificateExpiryResponse build(java.util.Map<String, ?> map) throws Exception {
        GetIosCertificateExpiryResponse self = new GetIosCertificateExpiryResponse();
        return TeaModel.build(map, self);
    }

    public GetIosCertificateExpiryResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetIosCertificateExpiryResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetIosCertificateExpiryResponse setBody(GetIosCertificateExpiryResponseBody body) {
        this.body = body;
        return this;
    }
    public GetIosCertificateExpiryResponseBody getBody() {
        return this.body;
    }

}
