// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountLicenceResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAccountLicenceResponseBody body;

    public static GetAccountLicenceResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAccountLicenceResponse self = new GetAccountLicenceResponse();
        return TeaModel.build(map, self);
    }

    public GetAccountLicenceResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAccountLicenceResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAccountLicenceResponse setBody(GetAccountLicenceResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAccountLicenceResponseBody getBody() {
        return this.body;
    }

}
