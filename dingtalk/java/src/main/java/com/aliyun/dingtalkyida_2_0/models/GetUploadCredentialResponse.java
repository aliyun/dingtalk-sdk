// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkyida_2_0.models;

import com.aliyun.tea.*;

public class GetUploadCredentialResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetUploadCredentialResponseBody body;

    public static GetUploadCredentialResponse build(java.util.Map<String, ?> map) throws Exception {
        GetUploadCredentialResponse self = new GetUploadCredentialResponse();
        return TeaModel.build(map, self);
    }

    public GetUploadCredentialResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetUploadCredentialResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetUploadCredentialResponse setBody(GetUploadCredentialResponseBody body) {
        this.body = body;
        return this;
    }
    public GetUploadCredentialResponseBody getBody() {
        return this.body;
    }

}
