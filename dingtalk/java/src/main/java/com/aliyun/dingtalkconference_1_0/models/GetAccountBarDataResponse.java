// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountBarDataResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetAccountBarDataResponseBody body;

    public static GetAccountBarDataResponse build(java.util.Map<String, ?> map) throws Exception {
        GetAccountBarDataResponse self = new GetAccountBarDataResponse();
        return TeaModel.build(map, self);
    }

    public GetAccountBarDataResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetAccountBarDataResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetAccountBarDataResponse setBody(GetAccountBarDataResponseBody body) {
        this.body = body;
        return this;
    }
    public GetAccountBarDataResponseBody getBody() {
        return this.body;
    }

}
